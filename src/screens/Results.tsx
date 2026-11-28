import { useEffect, useMemo, useRef, useState } from 'react'
import { ArrowLeft, Check, CircleDashed, ClipboardList, Download, Flag, Loader2, RotateCcw, X } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Logo, ThemeToggle } from '@/components/Logo'
import { ReportDialog } from '@/components/ReportDialog'
import { useToast } from '@/components/ui/toast'
import { loadReports, saveReports } from '@/lib/storage'
import { RichText, CodeBlock } from '@/components/RichText'
import { gradeCoding, totals } from '@/lib/grading'
import { cn, flattenQuestions as flatten, formatDuration } from '@/lib/utils'
import type { CodingQuestion, ExamResult, MultipleChoiceQuestion, QResult, QuestionReport, ReportCategory } from '@/types'
import { Problem, fmt, fmtArgs } from './workspace/CodingView'

type Filter = 'all' | 'correct' | 'incorrect' | 'unanswered' | 'coding'

let activeGrading: number | null = null

const statusMeta: Record<QResult['status'], { label: string; cls: string }> = {
  correct: { label: 'Đúng', cls: 'bg-success-soft text-success' },
  incorrect: { label: 'Sai', cls: 'bg-danger-soft text-danger' },
  unanswered: { label: 'Chưa trả lời', cls: 'bg-muted text-muted-foreground' },
  grading: { label: 'Đang chấm…', cls: 'bg-muted text-muted-foreground' },
  manual: { label: 'Cần chấm thủ công', cls: 'bg-warn-soft text-warn' },
}

export function Results({ result, onGraded, onRetake, onBack }: {
  result: ExamResult
  onGraded: (qr: QResult) => void
  onRetake: () => void
  onBack: () => void
}) {
  const { exam } = result
  const [filter, setFilter] = useState<Filter>('all')
  const [moduleId, setModuleId] = useState('all')
  const [gradingText, setGradingText] = useState('')
  const [scrollTo, setScrollTo] = useState<string | null>(null)
  const reviewRef = useRef<HTMLElement>(null)
  const toast = useToast()
  const [reports, setReports] = useState<QuestionReport[]>(loadReports)
  const [reporting, setReporting] = useState<{ id: string; number: number } | null>(null)
  useEffect(() => saveReports(reports), [reports])
  const reportFor = (qid: string) => reports.find((r) => r.examId === exam.id && r.questionId === qid)
  const reportingQ = reporting ? flatten(exam).find((f) => f.q.id === reporting.id) : undefined

  const saveReport = (categories: ReportCategory[], note: string) => {
    if (!reportingQ) return
    const q = reportingQ.q
    const r: QuestionReport = {
      examId: exam.id, examTitle: exam.title, questionId: q.id, questionNumber: reportingQ.number, type: q.type,
      question: q.type === 'coding' ? q.title : q.question,
      ...(q.type === 'multiple_choice' ? { correct_answer: q.correct_answer } : {}),
      categories, note, createdAt: new Date().toISOString(),
    }
    setReports((xs) => [...xs.filter((x) => !(x.examId === exam.id && x.questionId === q.id)), r])
    toast('Đã lưu báo lỗi')
  }
  const removeReport = () => reporting && setReports((xs) => xs.filter((x) => !(x.examId === exam.id && x.questionId === reporting.id)))
  const exportReports = () => {
    const url = URL.createObjectURL(new Blob([JSON.stringify({ app: 'AI Exam Prep', exported_at: new Date().toISOString(), reports }, null, 2)], { type: 'application/json' }))
    const a = document.createElement('a')
    a.href = url
    a.download = `bao-loi-cau-hoi-${new Date().toISOString().slice(0, 10)}.json`
    a.click()
    URL.revokeObjectURL(url)
  }

  const flat = useMemo(() => flatten(exam), [exam])
  const resById = useMemo(() => new Map(result.questions.map((r) => [r.id, r])), [result.questions])
  const t = totals(result.questions)

  // Grade coding questions with Pyodide (once per submission).
  useEffect(() => {
    if (!result.questions.some((r) => r.status === 'grading') || activeGrading === result.submittedAt) return
    activeGrading = result.submittedAt
    gradeCoding(result, onGraded, setGradingText).finally(() => {
      activeGrading = null
      setGradingText('')
    })
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [result.submittedAt])

  const matches = (r: QResult, f: Filter) =>
    f === 'all' ? true : f === 'coding' ? r.type === 'coding' : f === 'correct' ? r.status === 'correct' : f === 'incorrect' ? r.status === 'incorrect' : r.status === 'unanswered'

  const visible = flat.filter((f) => {
    const r = resById.get(f.q.id)!
    return matches(r, filter) && (moduleId === 'all' || f.moduleId === moduleId)
  })

  useEffect(() => {
    if (!scrollTo) return
    document.getElementById(`q-${scrollTo}`)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
    setScrollTo(null)
  }, [scrollTo, visible.length])

  const goTo = (id: string) => {
    if (!visible.some((f) => f.q.id === id)) { setFilter('all'); setModuleId('all') }
    setScrollTo(id)
  }

  const filters: [Filter, string][] = [
    ['all', 'Tất cả câu hỏi'], ['correct', 'Câu đúng'], ['incorrect', 'Câu sai'], ['unanswered', 'Chưa trả lời'], ['coding', 'Câu lập trình'],
  ]
  const count = (f: Filter) => result.questions.filter((r) => matches(r, f)).length

  const moduleRows = exam.modules.map((m) => {
    const tt = totals(result.questions.filter((r) => r.moduleId === m.id))
    return { m, tt, pct: tt.possible > 0 ? (tt.earned / tt.possible) * 100 : 0 }
  })
  const fmtPts = (n: number) => (Math.round(n * 100) / 100).toString()

  return (
    <div className="min-h-screen">
      <header className="sticky top-0 z-20 border-b bg-background/85 backdrop-blur">
        <div className="mx-auto flex h-14 max-w-5xl items-center justify-between px-4">
          <Logo onClick={onBack} />
          <ThemeToggle />
        </div>
      </header>

      <main className="mx-auto max-w-5xl space-y-8 px-4 pb-20 pt-8">
        {/* Summary */}
        <section>
          <p className="text-[13px] text-muted-foreground">Kết quả</p>
          <h1 className="text-xl font-semibold tracking-tight">{exam.title}</h1>

          {t.grading > 0 && (
            <div className="mt-4 flex items-center gap-2 rounded-lg border bg-muted/60 px-3 py-2 text-[13px]" role="status">
              <Loader2 size={14} className="animate-spin" /> Đang chấm {t.grading} câu lập trình bằng test case… {gradingText && <span className="text-muted-foreground">{gradingText}</span>}
            </div>
          )}

          <div className="mt-4 grid gap-4 md:grid-cols-[220px_1fr]">
            <div className="flex flex-col justify-center rounded-xl border bg-card p-5">
              <div className="text-[12.5px] text-muted-foreground">Điểm số</div>
              <div className="mt-1 flex items-baseline gap-1">
                <span className="text-5xl font-semibold tabular-nums tracking-tight" data-testid="score">{t.score}</span>
                <span className="text-lg text-muted-foreground">/100</span>
              </div>
              {t.manual > 0 && <p className="mt-2 text-[12px] leading-snug text-warn">Chưa gồm {t.manual} câu cần chấm thủ công.</p>}
              {t.grading > 0 && <p className="mt-2 text-[12px] leading-snug text-muted-foreground">Điểm tạm thời, chưa gồm câu đang chấm.</p>}
            </div>
            <div className="grid grid-cols-2 gap-3 sm:grid-cols-3">
              <Tile label="Câu đúng" value={t.correct} tone="success" />
              <Tile label="Câu sai" value={t.incorrect} tone="danger" />
              <Tile label="Chưa trả lời" value={t.unanswered} />
              <Tile label="Điểm lập trình" value={t.codingPossible > 0 ? `${fmtPts(t.codingEarned)}/${fmtPts(t.codingPossible)}` : '—'} />
              <Tile label="Thời gian làm bài" value={formatDuration(result.elapsedSec)} small />
              <Tile label="Chế độ" value={result.mode === 'practice' ? 'Luyện tập' : result.timed ? `Thi · ${exam.duration_minutes} phút` : 'Thi · không tính giờ'} small />
            </div>
          </div>

          <div className="mt-4 rounded-xl border bg-card p-5">
            <h2 className="text-[13px] font-semibold">Điểm theo module</h2>
            <ul className="mt-3 space-y-3">
              {moduleRows.map(({ m, tt, pct }) => (
                <li key={m.id}>
                  <div className="flex items-baseline justify-between gap-3 text-[13px]">
                    <span>{m.title}</span>
                    <span className="shrink-0 tabular-nums text-muted-foreground">{tt.possible > 0 ? `${fmtPts(tt.earned)}/${fmtPts(tt.possible)} điểm` : 'Chưa có điểm'}</span>
                  </div>
                  <div className="mt-1.5 h-1.5 overflow-hidden rounded-full bg-muted"><div className="h-full rounded-full bg-primary" style={{ width: `${pct}%` }} /></div>
                </li>
              ))}
            </ul>
          </div>

          <div className="mt-4 flex flex-wrap gap-2">
            <Button variant="primary" onClick={onRetake}><RotateCcw size={15} /> Làm lại đề</Button>
            <Button onClick={() => { setFilter('all'); setModuleId('all'); reviewRef.current?.scrollIntoView({ behavior: 'smooth' }) }}><ClipboardList size={15} /> Xem lại bài làm</Button>
            <Button variant="ghost" onClick={onBack}><ArrowLeft size={15} /> Về danh sách đề</Button>
          </div>
        </section>

        {/* Review */}
        <section ref={reviewRef} className="scroll-mt-20">
          <div className="flex items-center justify-between gap-3">
            <h2 className="text-lg font-semibold tracking-tight">Xem lại bài làm</h2>
            {reports.length > 0 && <Button size="sm" onClick={exportReports}><Download size={14} /> Xuất báo lỗi ({reports.length})</Button>}
          </div>

          <div className="mt-3 flex flex-wrap items-center gap-2">
            {filters.map(([f, label]) => (
              <button
                key={f}
                onClick={() => setFilter(f)}
                className={cn('rounded-full border px-3 py-1 text-[12.5px] transition-colors', filter === f ? 'border-primary bg-primary-soft font-medium text-primary' : 'bg-card text-muted-foreground hover:bg-muted')}
              >
                {label} <span className="tabular-nums opacity-70">{count(f)}</span>
              </button>
            ))}
            <select
              value={moduleId}
              onChange={(e) => setModuleId(e.target.value)}
              aria-label="Theo module"
              className={cn('h-[30px] max-w-full rounded-full border bg-card px-3 text-[12.5px] outline-none focus:ring-2 focus:ring-primary/40', moduleId !== 'all' && 'border-primary text-primary')}
            >
              <option value="all">Theo module: tất cả</option>
              {exam.modules.map((m) => <option key={m.id} value={m.id}>{m.title}</option>)}
            </select>
          </div>

          <div className="mt-4 flex flex-wrap gap-1.5" aria-label="Chuyển đến câu hỏi">
            {flat.map((f) => {
              const r = resById.get(f.q.id)!
              return (
                <button
                  key={f.q.id}
                  onClick={() => goTo(f.q.id)}
                  title={`Câu ${f.number}: ${statusMeta[r.status].label}`}
                  className={cn(
                    'h-8 w-8 rounded-md border text-[12px] font-medium tabular-nums transition-opacity hover:opacity-80',
                    r.status === 'correct' && 'border-success/50 bg-success-soft text-success',
                    r.status === 'incorrect' && 'border-danger/50 bg-danger-soft text-danger',
                    (r.status === 'unanswered' || r.status === 'grading') && 'bg-muted text-muted-foreground',
                    r.status === 'manual' && 'border-dashed border-warn/60 bg-warn-soft text-warn',
                  )}
                >
                  {f.number}
                </button>
              )
            })}
          </div>

          <div className="mt-5 space-y-5">
            {visible.length === 0 && <p className="rounded-xl border border-dashed py-10 text-center text-[13px] text-muted-foreground">Không có câu hỏi nào khớp bộ lọc.</p>}
            {visible.map((f) => {
              const r = resById.get(f.q.id)!
              return (
                <article key={f.q.id} id={`q-${f.q.id}`} className="scroll-mt-20 overflow-hidden rounded-xl border bg-card">
                  <div className="flex flex-wrap items-center gap-2 border-b px-4 py-2.5 text-[12.5px]">
                    <span className="rounded-md bg-primary-soft px-2 py-0.5 font-semibold text-primary">Câu {f.number}</span>
                    <span className="text-muted-foreground">{f.moduleTitle}</span>
                    <span className="ml-auto flex items-center gap-2">
                      <button
                        onClick={() => setReporting({ id: f.q.id, number: f.number })}
                        className={cn('inline-flex items-center gap-1 rounded-md px-1.5 py-0.5 text-[12px] hover:bg-muted', reportFor(f.q.id) ? 'text-warn' : 'text-muted-foreground')}
                      >
                        <Flag size={12} fill={reportFor(f.q.id) ? 'currentColor' : 'none'} /> {reportFor(f.q.id) ? 'Đã báo lỗi' : 'Báo lỗi câu hỏi'}
                      </button>
                      <span className="tabular-nums text-muted-foreground">{r.gradable && r.status !== 'grading' ? `${fmtPts(r.earned)}/${fmtPts(r.points)} điểm` : `${fmtPts(r.points)} điểm`}</span>
                      <span className={cn('rounded-md px-2 py-0.5 font-medium', statusMeta[r.status].cls, r.status === 'incorrect' && r.earned > 0 && 'bg-warn-soft text-warn')}>
                        {r.status === 'incorrect' && r.earned > 0 ? 'Đúng một phần' : statusMeta[r.status].label}
                      </span>
                    </span>
                  </div>
                  {f.q.type === 'multiple_choice' ? <McqReview q={f.q} r={r} /> : <CodingReview q={f.q} r={r} answer={result.answers[f.q.id]} />}
                </article>
              )
            })}
          </div>
        </section>
      </main>

      <ReportDialog
        open={!!reporting}
        onOpenChange={(o) => !o && setReporting(null)}
        label={reporting ? `câu ${reporting.number}` : ''}
        isCoding={reportingQ?.q.type === 'coding'}
        existing={reporting ? reportFor(reporting.id) : undefined}
        onSave={saveReport}
        onRemove={removeReport}
      />
    </div>
  )
}

function Tile({ label, value, tone, small }: { label: string; value: string | number; tone?: 'success' | 'danger'; small?: boolean }) {
  return (
    <div className="rounded-xl border bg-card px-4 py-3">
      <div className="text-[12px] text-muted-foreground">{label}</div>
      <div className={cn('mt-0.5 font-semibold tabular-nums', small ? 'text-[14px] leading-7' : 'text-xl', tone === 'success' && 'text-success', tone === 'danger' && 'text-danger')}>{value}</div>
    </div>
  )
}

export function McqReview({ q, r }: { q: MultipleChoiceQuestion; r: QResult }) {
  const chosen = r.answer
  return (
    <div className="space-y-4 p-4 sm:p-5">
      <RichText text={q.question} className="text-[15.5px]" />
      <div className="space-y-2">
        {(Object.entries(q.options) as [string, string][]).map(([k, text]) => {
          const isCorrect = k === q.correct_answer
          const isWrongPick = k === chosen && !isCorrect
          return (
            <div
              key={k}
              className={cn(
                'flex items-start gap-3 rounded-lg border px-3.5 py-2.5',
                isCorrect && 'border-success bg-success-soft',
                isWrongPick && 'border-danger bg-danger-soft',
              )}
            >
              <span className="mt-0.5 flex h-[18px] w-[18px] shrink-0 items-center justify-center">
                {isCorrect ? <Check size={17} className="text-success" strokeWidth={3} /> : isWrongPick ? <X size={17} className="text-danger" strokeWidth={3} /> : <span className="h-[14px] w-[14px] rounded-full border-2 border-muted-foreground/30" />}
              </span>
              <span className="w-4 shrink-0 text-[13px] font-semibold text-muted-foreground">{k}</span>
              <RichText text={text} className="min-w-0 flex-1 text-[14.5px]" />
              <span className="shrink-0 text-[11.5px] font-medium">
                {isCorrect && chosen === k && <span className="text-success">Bạn chọn · Đúng</span>}
                {isCorrect && chosen !== k && <span className="text-success">Đáp án đúng</span>}
                {isWrongPick && <span className="text-danger">Bạn chọn</span>}
              </span>
            </div>
          )
        })}
      </div>
      {!chosen && <p className="text-[13px] text-muted-foreground">Bạn chưa trả lời câu này. Đáp án đúng là <b className="text-foreground">{q.correct_answer}</b>.</p>}
      {q.explanation && (
        <div className="rounded-lg bg-muted/60 p-3.5">
          <div className="mb-1 text-[12.5px] font-semibold">
            {r.status === 'incorrect' || r.status === 'unanswered' ? `Vì sao đáp án đúng là ${q.correct_answer}?` : 'Giải thích'}
          </div>
          <RichText text={q.explanation} className="text-[14px]" />
        </div>
      )}
    </div>
  )
}

function CodingReview({ q, r, answer }: { q: CodingQuestion; r: QResult; answer?: string }) {
  const tests = q.test_cases ?? []
  const userCode = answer && answer.trim() ? answer : null
  return (
    <div className="space-y-5 p-4 sm:p-5">
      <div className="scroll-thin max-h-80 overflow-y-auto rounded-lg border [&>div]:!h-auto [&>div]:!overflow-visible"><Problem q={q} /></div>

      {r.status === 'manual' && (
        <div className="rounded-lg border border-warn/50 bg-warn-soft px-3.5 py-2.5 text-[13px]">
          <b>Cần chấm thủ công.</b>{' '}
          {r.gradeError ? `Không thể chạy tự động: ${r.gradeError}` : 'Câu này không có test case nên không thể chấm tự động; hệ thống không tự cho điểm.'}
        </div>
      )}
      {r.status === 'grading' && <div className="flex items-center gap-2 text-[13px] text-muted-foreground"><Loader2 size={14} className="animate-spin" /> Đang chạy test case…</div>}

      <div className="grid gap-4 lg:grid-cols-2">
        <div className="min-w-0">
          <div className="mb-1 text-[12.5px] font-semibold">Bài làm của bạn</div>
          {userCode ? <CodeBlock code={userCode} className="!mt-0 max-h-96" /> : <div className="rounded-md border border-dashed px-3 py-6 text-center text-[13px] text-muted-foreground">Bạn chưa viết code cho câu này.</div>}
        </div>
        <div className="min-w-0">
          <div className="mb-1 text-[12.5px] font-semibold">Đáp án tham khảo</div>
          {q.reference_solution ? <CodeBlock code={q.reference_solution} className="!mt-0 max-h-96" /> : <div className="rounded-md border border-dashed px-3 py-6 text-center text-[13px] text-muted-foreground">Đề không cung cấp đáp án tham khảo.</div>}
        </div>
      </div>

      {tests.length > 0 && (
        <div>
          <div className="mb-1.5 flex items-baseline justify-between text-[12.5px] font-semibold">
            <span>Kết quả test case</span>
            {r.tests && <span className="font-normal text-muted-foreground">{r.tests.filter((x) => x.passed).length}/{tests.length} đạt</span>}
          </div>
          <div className="scroll-thin overflow-x-auto rounded-lg border">
            <table className="w-full min-w-[560px] text-left text-[12.5px]">
              <thead className="bg-muted/60 text-muted-foreground">
                <tr><th className="px-3 py-1.5 font-medium">#</th><th className="px-3 py-1.5 font-medium">Input</th><th className="px-3 py-1.5 font-medium">Expected output</th><th className="px-3 py-1.5 font-medium">Actual output</th><th className="px-3 py-1.5 font-medium">Kết quả</th></tr>
              </thead>
              <tbody className="divide-y font-mono">
                {tests.map((tc, i) => {
                  const o = r.tests?.[i]
                  return (
                    <tr key={i} className={cn('align-top', o && (o.passed ? 'bg-success-soft/50' : 'bg-danger-soft/50'))}>
                      <td className="px-3 py-1.5 text-muted-foreground">{i + 1}{tc.hidden && <span className="ml-1 font-sans text-[10px]">(ẩn)</span>}</td>
                      <td className="max-w-[220px] break-all px-3 py-1.5">{fmtArgs(tc)}</td>
                      <td className="max-w-[200px] break-all px-3 py-1.5">{fmt(tc.expected)}</td>
                      <td className="max-w-[240px] px-3 py-1.5">{o ? (o.error ? <span className="whitespace-pre-wrap break-words text-danger">{o.error}</span> : <span className="break-all">{o.actual}</span>) : <span className="text-muted-foreground">—</span>}</td>
                      <td className="px-3 py-1.5 font-sans">
                        {o ? (o.passed ? <span className="inline-flex items-center gap-1 text-success"><Check size={13} strokeWidth={3} /> Đạt</span> : <span className="inline-flex items-center gap-1 text-danger"><X size={13} strokeWidth={3} /> Sai</span>) : <CircleDashed size={13} className="text-muted-foreground" />}
                      </td>
                    </tr>
                  )
                })}
              </tbody>
            </table>
          </div>
        </div>
      )}

      {q.explanation && (
        <div className="rounded-lg bg-muted/60 p-3.5">
          <div className="mb-1 text-[12.5px] font-semibold">Giải thích</div>
          <RichText text={q.explanation} className="text-[14px]" />
        </div>
      )}
    </div>
  )
}
