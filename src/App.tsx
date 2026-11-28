import { useCallback, useEffect, useMemo, useState } from 'react'
import { ToastProvider, useToast } from '@/components/ui/toast'
import { buildResult } from '@/lib/grading'
import { bundledExams, loadExams, loadResult, loadSession, mergeExams, saveExams, saveResult, saveSession } from '@/lib/storage'
import type { Exam, ExamMode, ExamResult, QResult, Session } from '@/types'
import { ExamList } from '@/screens/ExamList'
import { ImportDialog } from '@/screens/ImportDialog'
import { Workspace } from '@/screens/Workspace'
import { Results } from '@/screens/Results'

type View = 'list' | 'exam' | 'result'

function Main() {
  const toast = useToast()
  const [userExams, setUserExams] = useState<Exam[]>(loadExams)
  const exams = useMemo(() => mergeExams(userExams), [userExams])
  const bundledIds = useMemo(() => new Set(bundledExams.map((e) => e.id)), [])
  const overriddenIds = useMemo(() => new Set(userExams.map((e) => e.id).filter((id) => bundledIds.has(id))), [userExams, bundledIds])
  const [session, setSession] = useState<Session | null>(loadSession)
  const [result, setResult] = useState<ExamResult | null>(loadResult)
  const [view, setView] = useState<View>('list')
  const [importOpen, setImportOpen] = useState(false)
  const [editing, setEditing] = useState<Exam | null>(null)

  useEffect(() => saveExams(userExams), [userExams])
  useEffect(() => saveResult(result), [result])

  const exam = session ? exams.find((e) => e.id === session.examId) : undefined

  // A stored session whose exam was deleted is unusable.
  useEffect(() => {
    if (session && !exam) { saveSession(null); setSession(null) }
  }, [session, exam])

  const start = useCallback((e: Exam, mode: ExamMode) => {
    const first = e.modules.find((m) => m.questions.length)?.questions[0]
    if (!first) return toast('Đề thi này chưa có câu hỏi.', 'err')
    const s: Session = { examId: e.id, answers: {}, flags: {}, currentId: first.id, elapsedSec: 0, timed: mode === 'exam', mode, checked: {}, startedAt: Date.now() }
    saveSession(s)
    setSession(s)
    setView('exam')
  }, [toast])

  const exitWorkspace = () => {
    setSession(loadSession()) // pick up latest autosave
    setView('list')
  }

  const submit = (answers: Record<string, string>, elapsedSec: number) => {
    if (!exam || !session) return
    const r = { ...buildResult(exam, answers, elapsedSec, session.timed), mode: session.mode ?? (session.timed ? 'exam' : 'practice') } as ExamResult
    saveSession(null)
    setSession(null)
    setResult(r)
    setView('result')
  }

  const graded = useCallback((qr: QResult) => {
    setResult((r) => (r ? { ...r, questions: r.questions.map((x) => (x.id === qr.id ? qr : x)) } : r))
  }, [])

  const remove = (e: Exam) => {
    setUserExams((xs) => xs.filter((x) => x.id !== e.id))
    if (session?.examId === e.id) { saveSession(null); setSession(null) }
    toast('Đã xóa đề thi')
  }

  const restore = (e: Exam) => {
    setUserExams((xs) => xs.filter((x) => x.id !== e.id))
    if (session?.examId === e.id) { saveSession(null); setSession(null) }
    toast('Đã khôi phục bản gốc')
  }

  const confirmImport = (e: Exam, replaceId?: string) => {
    setUserExams((xs) => {
      const without = xs.filter((x) => x.id !== e.id && x.id !== replaceId)
      const at = xs.findIndex((x) => x.id === (replaceId ?? e.id))
      return at >= 0 ? [...without.slice(0, at), e, ...without.slice(at)] : [...xs, e]
    })
    // Editing/overwriting the exam of an unfinished attempt invalidates that attempt.
    if (session && (session.examId === e.id || session.examId === replaceId)) { saveSession(null); setSession(null) }
    toast(replaceId ? 'Đã cập nhật đề thi' : 'Đã nhập đề thi')
  }

  if (view === 'exam' && session && exam) {
    return <Workspace key={session.startedAt} exam={exam} initial={session} onExit={exitWorkspace} onSubmit={submit} />
  }
  if (view === 'result' && result) {
    return (
      <Results
        result={result}
        onGraded={graded}
        onBack={() => setView('list')}
        onRetake={() => { const e = exams.find((x) => x.id === result.exam.id) ?? result.exam; start(e, result.mode ?? (result.timed ? 'exam' : 'practice')) }}
      />
    )
  }

  return (
    <>
      <ExamList
        exams={exams}
        session={session}
        result={result}
        onStart={start}
        onResume={() => setView('exam')}
        onDelete={remove}
        onRestore={restore}
        bundledIds={bundledIds}
        overriddenIds={overriddenIds}
        onAdd={() => { setEditing(null); setImportOpen(true) }}
        onEdit={(e) => { setEditing(e); setImportOpen(true) }}
        onViewResult={() => setView('result')}
      />
      <ImportDialog open={importOpen} onOpenChange={setImportOpen} existingIds={exams.map((e) => e.id)} editing={editing} onConfirm={confirmImport} />
    </>
  )
}

export default function App() {
  return (
    <ToastProvider>
      <Main />
    </ToastProvider>
  )
}
