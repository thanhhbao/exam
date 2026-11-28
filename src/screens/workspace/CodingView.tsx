import { useRef, useState } from 'react'
import { CheckCircle2, Loader2, Play, RotateCcw, Save, XCircle } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Modal } from '@/components/ui/dialog'
import { RichText, CodeBlock } from '@/components/RichText'
import { SplitPane } from '@/components/SplitPane'
import { CodeEditor } from '@/components/CodeEditor'
import { useIsDark, useMediaQuery } from '@/lib/hooks'
import { pyRunner } from '@/lib/pyRunner'
import { cn } from '@/lib/utils'
import type { CodingQuestion, TestCase, TestOutcome } from '@/types'

interface Out { stdout: string; error: string | null; tests: TestOutcome[] | null; shown: TestCase[]; hidden: number }

export const fmt = (v: unknown) => {
  try { const s = JSON.stringify(v); return s.length > 300 ? s.slice(0, 300) + '…' : s }
  catch { return String(v) }
}
export const fmtArgs = (t: TestCase) =>
  [...(t.args ?? []).map(fmt), ...Object.entries(t.kwargs ?? {}).map(([k, v]) => `${k}=${fmt(v)}`)].join(', ')

export function Problem({ q, number, moduleTitle }: { q: CodingQuestion; number?: number; moduleTitle?: string }) {
  return (
    <div className="scroll-thin h-full overflow-y-auto px-5 py-5">
      <div className="flex flex-wrap items-center gap-2 text-[12.5px] text-muted-foreground">
        {number !== undefined && <span className="rounded-md bg-primary-soft px-2 py-0.5 font-semibold text-primary">Câu {number}</span>}
        {moduleTitle && <span>{moduleTitle}</span>}
        <span>{number !== undefined || moduleTitle ? '· ' : ''}Python · {q.points} điểm</span>
      </div>
      <h2 className="mt-3 text-[18px] font-semibold tracking-tight">{q.title}</h2>
      <RichText text={q.description} className="mt-3 text-[14.5px]" />
      {q.requirements && q.requirements.length > 0 && (
        <section className="mt-5">
          <h3 className="text-[13px] font-semibold">Yêu cầu</h3>
          <ul className="mt-1.5 list-disc space-y-1 pl-5 text-[14px]">{q.requirements.map((r, i) => <li key={i}><RichText text={r} className="inline" /></li>)}</ul>
        </section>
      )}
      {q.examples?.map((ex, i) => (
        <section key={i} className="mt-5">
          <h3 className="text-[13px] font-semibold">Ví dụ {q.examples!.length > 1 ? i + 1 : ''}</h3>
          <div className="mt-1.5 text-[12px] text-muted-foreground">Input</div>
          <CodeBlock code={ex.input} className="!my-1" />
          <div className="mt-1.5 text-[12px] text-muted-foreground">Output</div>
          <CodeBlock code={ex.output} className="!my-1" />
        </section>
      ))}
      {q.constraints && q.constraints.length > 0 && (
        <section className="mt-5">
          <h3 className="text-[13px] font-semibold">Ràng buộc</h3>
          <ul className="mt-1.5 list-disc space-y-1 pl-5 text-[14px]">{q.constraints.map((r, i) => <li key={i}><RichText text={r} className="inline" /></li>)}</ul>
        </section>
      )}
    </div>
  )
}

export function CodingView({ q, number, moduleTitle, code, practice, onChange, onSave }: {
  q: CodingQuestion
  number: number
  moduleTitle: string
  code: string
  /** Practice mode: run every test (incl. hidden) and reveal the reference solution. */
  practice?: boolean
  onChange: (v: string) => void
  onSave: () => void
}) {
  const dark = useIsDark()
  const desktop = useMediaQuery('(min-width: 768px)')
  const [running, setRunning] = useState(false)
  const [status, setStatus] = useState('')
  const [out, setOut] = useState<Out | null>(null)
  const [confirmReset, setConfirmReset] = useState(false)
  const [showRef, setShowRef] = useState(false)
  // Always run the latest editor content, independent of React render timing.
  const codeRef = useRef(code)
  codeRef.current = code
  const change = (v: string) => { codeRef.current = v; onChange(v) }

  const run = async (allTests = false) => {
    if (running) return
    setRunning(true)
    setOut(null)
    const src = codeRef.current
    try {
      const r = await pyRunner.run(src, setStatus)
      const all = q.test_cases ?? []
      const shown = allTests ? all : all.filter((t) => !t.hidden)
      let tests: TestOutcome[] | null = null
      if (!r.error && q.entry_point && shown.length) tests = await pyRunner.test(src, q.entry_point, shown, setStatus)
      setOut({ stdout: r.stdout, error: r.error, tests, shown, hidden: all.length - shown.length })
    } catch (e) {
      setOut({ stdout: '', error: e instanceof Error ? e.message : String(e), tests: null, shown: [], hidden: 0 })
    } finally {
      setRunning(false)
      setStatus('')
    }
  }

  const editor = (
    <div className="flex h-full min-h-0 flex-col">
      <div className="flex h-10 shrink-0 items-center justify-between gap-2 border-b px-3">
        <span className="font-mono text-[12px] text-muted-foreground">Python 3</span>
        <div className="flex items-center gap-1.5">
          <Button variant="ghost" size="sm" onClick={() => setConfirmReset(true)} title="Đặt lại về code khởi tạo"><RotateCcw size={14} /><span className="hidden sm:inline">Đặt lại</span></Button>
          <Button size="sm" onClick={() => run()} disabled={running} title="Ctrl/⌘ + Enter">
            {running ? <Loader2 size={14} className="animate-spin" /> : <Play size={14} />} Chạy code
          </Button>
          <Button variant="primary" size="sm" onClick={onSave} title="Ctrl/⌘ + S"><Save size={14} /> Lưu câu trả lời</Button>
        </div>
      </div>
      <div className="min-h-0 flex-1">
        <CodeEditor value={code} onChange={change} dark={dark} onRun={() => run()} onSave={onSave} />
      </div>
    </div>
  )

  const consolePane = (
    <div className="flex h-full min-h-0 flex-col bg-card">
      <div className="flex h-8 shrink-0 items-center justify-between border-b px-3 text-[12px] font-medium text-muted-foreground">
        <span>Console</span>
        <span className="flex items-center gap-3">
          {practice && q.entry_point && (q.test_cases?.length ?? 0) > 0 && (
            <button className="hover:text-foreground disabled:opacity-50" disabled={running} onClick={() => run(true)}>Chạy tất cả test</button>
          )}
          {practice && q.reference_solution && <button className="hover:text-foreground" onClick={() => setShowRef((v) => !v)}>{showRef ? 'Ẩn đáp án mẫu' : 'Xem đáp án mẫu'}</button>}
          {out && <button className="hover:text-foreground" onClick={() => setOut(null)}>Xóa</button>}
        </span>
      </div>
      <div className="scroll-thin min-h-0 flex-1 space-y-2 overflow-auto p-3 font-mono text-[12.5px] leading-relaxed">
        {running && <div className="flex items-center gap-2 text-muted-foreground"><Loader2 size={13} className="animate-spin" /> {status || 'Đang chạy…'}</div>}
        {!running && !out && <div className="text-muted-foreground">Bấm “Chạy code” (Ctrl/⌘ + Enter) để xem output và kết quả test ví dụ.</div>}
        {out && (
          <>
            {out.stdout && <pre className="whitespace-pre-wrap break-words">{out.stdout}</pre>}
            {out.error && <pre className="whitespace-pre-wrap break-words text-danger">{out.error}</pre>}
            {!out.stdout && !out.error && !out.tests && <div className="text-muted-foreground">(Không có output)</div>}
            {out.tests && (
              <div className="space-y-1.5 border-t pt-2">
                <div className="font-sans text-[12px] font-medium text-muted-foreground">
                  Test ví dụ: {out.tests.filter((t) => t.passed).length}/{out.tests.length} đạt
                  {out.hidden > 0 && ` · còn ${out.hidden} test ẩn sẽ chấm khi nộp bài`}
                </div>
                {out.tests.map((t, i) => (
                  <div key={i} className={cn('rounded-md border px-2.5 py-1.5', t.passed ? 'border-success/40 bg-success-soft' : 'border-danger/40 bg-danger-soft')}>
                    <div className="flex items-center gap-1.5 font-sans font-medium">
                      {t.passed ? <CheckCircle2 size={13} className="text-success" /> : <XCircle size={13} className="text-danger" />} Test {i + 1}
                    </div>
                    <div className="break-all text-muted-foreground">input: {q.entry_point}({fmtArgs(out.shown[i])})</div>
                    <div className="break-all">expected: {fmt(out.shown[i].expected)}</div>
                    {t.error ? <pre className="whitespace-pre-wrap break-words text-danger">{t.error}</pre> : <div className="break-all">actual: {t.actual}</div>}
                  </div>
                ))}
              </div>
            )}
          </>
        )}
        {practice && showRef && q.reference_solution && (
          <div className="space-y-2 border-t pt-2 font-sans">
            <div className="text-[12px] font-medium text-muted-foreground">Đáp án mẫu</div>
            <CodeBlock code={q.reference_solution} className="!my-0" />
            {q.explanation && <RichText text={q.explanation} className="text-[13px]" />}
          </div>
        )}
      </div>
    </div>
  )

  return (
    <div className="flex h-full min-h-0 flex-col">
      {desktop ? (
        <SplitPane
          direction="horizontal"
          storageKey="aep:split-h"
          initial={0.42}
          min={0.22}
          a={<Problem q={q} number={number} moduleTitle={moduleTitle} />}
          b={<SplitPane direction="vertical" storageKey="aep:split-v" initial={0.64} min={0.25} a={editor} b={consolePane} />}
        />
      ) : (
        <div className="scroll-thin h-full overflow-y-auto">
          <div className="border-b"><Problem q={q} number={number} moduleTitle={moduleTitle} /></div>
          <div className="h-[420px] border-b">{editor}</div>
          <div className="h-56">{consolePane}</div>
        </div>
      )}
      <Modal
        open={confirmReset}
        onOpenChange={setConfirmReset}
        title="Đặt lại code?"
        description="Code hiện tại sẽ bị thay bằng code khởi tạo của đề."
        footer={
          <>
            <Button variant="ghost" onClick={() => setConfirmReset(false)}>Hủy</Button>
            <Button variant="danger" onClick={() => { change(q.starter_code ?? ''); setConfirmReset(false) }}>Đặt lại</Button>
          </>
        }
      />
    </div>
  )
}
