import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import { ArrowLeft, ChevronLeft, ChevronRight, Clock as ClockIcon, Flag, PanelRightClose, PanelRightOpen, Send } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Modal } from '@/components/ui/dialog'
import { ThemeToggle } from '@/components/Logo'
import { useToast } from '@/components/ui/toast'
import { useMediaQuery } from '@/lib/hooks'
import { saveSession } from '@/lib/storage'
import { cn, flattenQuestions, formatTime, isCodeAnswered } from '@/lib/utils'
import type { Exam, Session } from '@/types'
import { McqView } from './workspace/McqView'
import { CodingView } from './workspace/CodingView'
import { QuestionNav, Sidebar } from './workspace/Sidebar'

function Clock({ startElapsed, timed, limitSec, elapsedRef, persist, onExpire }: {
  startElapsed: number
  timed: boolean
  limitSec: number
  elapsedRef: React.MutableRefObject<number>
  persist: () => void
  onExpire: () => void
}) {
  const [elapsed, setElapsed] = useState(startElapsed)
  const expire = useRef(onExpire)
  expire.current = onExpire
  const persistRef = useRef(persist)
  persistRef.current = persist

  useEffect(() => {
    let last = Date.now()
    let ticks = 0
    const t = setInterval(() => {
      const now = Date.now()
      elapsedRef.current += (now - last) / 1000
      last = now
      setElapsed(elapsedRef.current)
      if (++ticks % 2 === 0) persistRef.current()
      if (timed && elapsedRef.current >= limitSec) { clearInterval(t); expire.current() }
    }, 1000)
    return () => clearInterval(t)
  }, [timed, limitSec, elapsedRef])

  const remaining = limitSec - elapsed
  const shown = timed ? remaining : elapsed
  return (
    <div
      className={cn(
        'flex items-center gap-1.5 rounded-md border px-2.5 py-1 font-mono text-[13px] font-medium tabular-nums',
        timed && remaining < 60 ? 'border-danger/50 bg-danger-soft text-danger' : timed && remaining < 300 ? 'border-warn/50 bg-warn-soft text-warn' : 'bg-card',
      )}
      title={timed ? 'Thời gian còn lại' : 'Thời gian đã làm (không giới hạn)'}
      role="timer"
    >
      <ClockIcon size={14} /> {formatTime(shown)}
    </div>
  )
}

export function Workspace({ exam, initial, onExit, onSubmit }: {
  exam: Exam
  initial: Session
  onExit: () => void
  onSubmit: (answers: Record<string, string>, elapsedSec: number) => void
}) {
  const toast = useToast()
  const isLg = useMediaQuery('(min-width: 1024px)')
  const flat = useMemo(() => flattenQuestions(exam), [exam])
  const [answers, setAnswers] = useState(initial.answers)
  const [flags, setFlags] = useState(initial.flags)
  const practice = (initial.mode ?? (initial.timed ? 'exam' : 'practice')) === 'practice'
  const [checked, setChecked] = useState<Record<string, boolean>>(initial.checked ?? {})
  const [currentId, setCurrentId] = useState(flat.some((f) => f.q.id === initial.currentId) ? initial.currentId : flat[0].q.id)
  const [sidebarOpen, setSidebarOpen] = useState(() => matchMedia('(min-width: 1024px)').matches)
  useEffect(() => { setSidebarOpen(isLg) }, [isLg]) // overlay on small screens starts closed
  const [submitOpen, setSubmitOpen] = useState(false)
  const [remainingAtOpen, setRemainingAtOpen] = useState(0)

  const elapsedRef = useRef(initial.elapsedSec)
  const submitted = useRef(false)
  const limitSec = exam.duration_minutes * 60

  const latest = useRef({ answers, flags, currentId, checked })
  latest.current = { answers, flags, currentId, checked }
  const persist = useCallback(() => {
    if (submitted.current) return
    saveSession({ examId: exam.id, timed: initial.timed, mode: initial.mode, startedAt: initial.startedAt, elapsedSec: Math.floor(elapsedRef.current), ...latest.current })
  }, [exam.id, initial.timed, initial.startedAt])

  useEffect(() => { persist() }, [answers, flags, currentId, checked, persist])
  useEffect(() => {
    window.addEventListener('beforeunload', persist)
    document.addEventListener('visibilitychange', persist)
    return () => { window.removeEventListener('beforeunload', persist); document.removeEventListener('visibilitychange', persist); persist() }
  }, [persist])

  const idx = Math.max(0, flat.findIndex((f) => f.q.id === currentId))
  const cur = flat[idx]
  const q = cur.q

  const isAnswered = useCallback((id: string) => {
    const f = flat.find((x) => x.q.id === id)!.q
    return f.type === 'multiple_choice' ? !!answers[id] : isCodeAnswered(answers[id], f.starter_code)
  }, [flat, answers])

  const answeredCount = flat.filter((f) => isAnswered(f.q.id)).length
  const flaggedCount = flat.filter((f) => flags[f.q.id]).length

  const go = (i: number) => flat[i] && setCurrentId(flat[i].q.id)
  const toggleFlag = useCallback(() => setFlags((f) => ({ ...f, [currentId]: !f[currentId] })), [currentId])
  const setAnswer = useCallback((id: string, v: string | null) => setAnswers((a) => {
    const n = { ...a }
    if (v === null) delete n[id]
    else n[id] = v
    return n
  }), [])

  const doSubmit = useCallback(() => {
    if (submitted.current) return
    submitted.current = true
    onSubmit(latest.current.answers, Math.floor(elapsedRef.current))
  }, [onSubmit])

  const openSubmit = () => {
    setRemainingAtOpen(Math.max(0, limitSec - elapsedRef.current))
    setSubmitOpen(true)
  }

  // Keyboard shortcuts (not while typing in the editor / dialogs)
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (submitOpen || e.metaKey || e.ctrlKey || e.altKey) return
      const t = e.target as HTMLElement
      if (t.closest('input, textarea, [contenteditable="true"], .monaco-editor, [role="dialog"]')) return
      if (e.key === 'ArrowRight') go(idx + 1)
      else if (e.key === 'ArrowLeft') go(idx - 1)
      else if (e.key.toLowerCase() === 'f') toggleFlag()
      else if (q.type === 'multiple_choice') {
        const k = /^[1-6]$/.test(e.key) ? 'ABCDEF'[+e.key - 1] : e.key.toUpperCase()
        if (k in q.options && !checked[q.id]) setAnswer(q.id, answers[q.id] === k ? null : k)
      }
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  })

  const navItems = flat.map((f) => ({ id: f.q.id, number: f.number, moduleId: f.moduleId }))
  const moduleStats = exam.modules.map((m) => ({
    m,
    answered: m.questions.filter((x) => isAnswered(x.id)).length,
    first: flat.find((f) => f.moduleId === m.id),
  }))

  return (
    <div className="flex h-screen flex-col">
      {/* Top header */}
      <header className="sticky top-0 z-20 flex h-12 shrink-0 items-center gap-2 border-b bg-card px-3">
        <Button variant="ghost" size="icon" onClick={onExit} aria-label="Quay lại danh sách đề" title="Quay lại (bài làm được lưu tự động)"><ArrowLeft size={16} /></Button>
        <div className="min-w-0 flex-1">
          <div className="truncate text-[14px] font-semibold leading-tight">{exam.title}</div>
          <div className="truncate text-[11.5px] leading-tight text-muted-foreground">{cur.moduleTitle}{practice ? ' · Luyện tập' : ''}</div>
        </div>
        <span className="hidden text-[13px] text-muted-foreground sm:inline">
          Đã trả lời <b className="font-semibold text-foreground">{answeredCount}</b>/{flat.length}
        </span>
        <Clock startElapsed={initial.elapsedSec} timed={initial.timed} limitSec={limitSec} elapsedRef={elapsedRef} persist={persist} onExpire={doSubmit} />
        <ThemeToggle />
        <Button variant="ghost" size="icon" onClick={() => setSidebarOpen((o) => !o)} aria-label="Bật/tắt danh sách câu hỏi" title="Danh sách câu hỏi">
          {sidebarOpen ? <PanelRightClose size={16} /> : <PanelRightOpen size={16} />}
        </Button>
        <Button variant="primary" size="sm" onClick={openSubmit}><Send size={13} /> {practice ? 'Kết thúc' : 'Nộp bài'}</Button>
      </header>

      {/* Modules */}
      <nav className="scroll-thin flex shrink-0 gap-1 overflow-x-auto border-b bg-card px-3 py-1.5" aria-label="Các phần thi">
        {moduleStats.map(({ m, answered, first }) => {
          const active = m.id === cur.moduleId
          return (
            <button
              key={m.id}
              disabled={!first}
              onClick={() => first && setCurrentId(first.q.id)}
              className={cn('flex shrink-0 items-center gap-2 rounded-md px-3 py-1.5 text-[13px] transition-colors', active ? 'bg-primary-soft font-medium text-primary' : 'text-muted-foreground hover:bg-muted hover:text-foreground')}
            >
              {m.title}
              <span className="rounded bg-background/70 px-1.5 text-[11px] tabular-nums">{answered}/{m.questions.length}</span>
            </button>
          )
        })}
      </nav>

      <div className="flex min-h-0 flex-1">
        <main className="flex min-w-0 flex-1 flex-col">
          <div className={cn('min-h-0 flex-1', q.type === 'coding' ? 'overflow-hidden' : 'scroll-thin overflow-y-auto')}>
            {q.type === 'multiple_choice' ? (
              <McqView key={q.id} q={q} number={cur.number} moduleTitle={cur.moduleTitle} answer={answers[q.id]} flagged={!!flags[q.id]} onSelect={(k) => setAnswer(q.id, k)} onFlag={toggleFlag}
                practice={practice ? { checked: !!checked[q.id], onCheck: () => setChecked((c) => ({ ...c, [q.id]: true })), onRetry: () => setChecked((c) => ({ ...c, [q.id]: false })) } : undefined} />
            ) : (
              <CodingView
                key={q.id}
                q={q}
                number={cur.number}
                moduleTitle={cur.moduleTitle}
                code={answers[q.id] ?? q.starter_code ?? ''}
                practice={practice}
                onChange={(v) => setAnswer(q.id, v)}
                onSave={() => { persist(); toast('Đã lưu câu trả lời') }}
              />
            )}
          </div>

          <footer className="flex h-14 shrink-0 items-center justify-between gap-2 border-t bg-card px-3">
            <Button onClick={() => go(idx - 1)} disabled={idx === 0}><ChevronLeft size={15} /> <span className="hidden sm:inline">Câu trước</span></Button>
            <div className="flex items-center gap-3">
              <span className="hidden text-[12.5px] text-muted-foreground sm:inline">Câu {cur.number}/{flat.length}</span>
              <Button
                onClick={toggleFlag}
                aria-pressed={!!flags[q.id]}
                className={cn(flags[q.id] && 'border-warn bg-warn-soft text-warn hover:bg-warn-soft')}
              >
                <Flag size={14} fill={flags[q.id] ? 'currentColor' : 'none'} /> Đánh dấu xem lại
              </Button>
            </div>
            <Button variant={idx === flat.length - 1 ? 'outline' : 'primary'} onClick={() => (idx === flat.length - 1 ? openSubmit() : go(idx + 1))}>
              <span className="hidden sm:inline">{idx === flat.length - 1 ? 'Nộp bài' : 'Câu tiếp theo'}</span> {idx === flat.length - 1 ? <Send size={14} /> : <ChevronRight size={15} />}
            </Button>
          </footer>
        </main>

        <Sidebar open={sidebarOpen} overlay={!isLg} onClose={() => setSidebarOpen(false)} answered={answeredCount} total={flat.length} flagged={flaggedCount}>
          <QuestionNav
            modules={exam.modules}
            items={navItems}
            currentId={currentId}
            isAnswered={isAnswered}
            flags={flags}
            onGo={(id) => { setCurrentId(id); if (!isLg) setSidebarOpen(false) }}
          />
        </Sidebar>
      </div>

      <Modal
        open={submitOpen}
        onOpenChange={setSubmitOpen}
        title={practice ? 'Kết thúc luyện tập?' : 'Nộp bài?'}
        description="Sau khi nộp, bạn không thể thay đổi câu trả lời."
        footer={
          <>
            <Button variant="ghost" onClick={() => setSubmitOpen(false)}>Tiếp tục làm bài</Button>
            <Button variant="primary" onClick={() => { setSubmitOpen(false); doSubmit() }}>Xác nhận nộp bài</Button>
          </>
        }
      >
        <dl className="divide-y rounded-lg border text-[14px]">
          {[
            ['Tổng số câu', flat.length],
            ['Đã trả lời', answeredCount],
            ['Chưa trả lời', flat.length - answeredCount],
            ['Đánh dấu xem lại', flaggedCount],
            ['Thời gian còn lại', initial.timed ? formatTime(remainingAtOpen) : 'Không giới hạn'],
          ].map(([k, v]) => (
            <div key={k as string} className="flex justify-between px-3 py-2">
              <dt className="text-muted-foreground">{k}</dt>
              <dd className={cn('font-medium tabular-nums', k === 'Chưa trả lời' && (v as number) > 0 && 'text-danger', k === 'Đánh dấu xem lại' && (v as number) > 0 && 'text-warn')}>{v}</dd>
            </div>
          ))}
        </dl>
      </Modal>
    </div>
  )
}
