import { Flag } from 'lucide-react'
import { RichText } from '@/components/RichText'
import { Button } from '@/components/ui/button'
import { McqReview } from '@/screens/Results'
import { cn } from '@/lib/utils'
import type { MultipleChoiceQuestion } from '@/types'

export function McqView({ q, number, moduleTitle, answer, flagged, practice, onSelect, onFlag }: {
  q: MultipleChoiceQuestion
  number: number
  moduleTitle: string
  answer?: string
  flagged: boolean
  /** Practice mode only: check the answer immediately. */
  practice?: { checked: boolean; onCheck: () => void; onRetry: () => void }
  onSelect: (k: string | null) => void
  onFlag: () => void
}) {
  return (
    <div className="mx-auto w-full max-w-3xl px-4 py-6 sm:py-8">
      <div className="flex items-center justify-between gap-3">
        <div className="flex min-w-0 items-center gap-2 text-[12.5px] text-muted-foreground">
          <span className="rounded-md bg-primary-soft px-2 py-0.5 font-semibold text-primary">Câu {number}</span>
          <span className="truncate">{moduleTitle}</span>
        </div>
        <button
          onClick={onFlag}
          aria-pressed={flagged}
          className={cn(
            'inline-flex shrink-0 items-center gap-1.5 rounded-md border px-2.5 py-1 text-[12.5px] transition-colors',
            flagged ? 'border-warn bg-warn-soft text-warn' : 'text-muted-foreground hover:bg-muted',
          )}
        >
          <Flag size={13} fill={flagged ? 'currentColor' : 'none'} /> {flagged ? 'Đã đánh dấu' : 'Đánh dấu'}
        </button>
      </div>

      {practice?.checked ? (
        <div className="-mx-4 mt-2 sm:-mx-5">
          <McqReview q={q} r={{ id: q.id, moduleId: '', type: q.type, points: q.points, gradable: true, answer, earned: answer === q.correct_answer ? q.points : 0, status: answer === q.correct_answer ? 'correct' : 'incorrect' }} />
        </div>
      ) : (
        <>
        <RichText text={q.question} className="mt-4 text-[16px] leading-[1.7]" />

        <div role="radiogroup" aria-label="Các đáp án" className="mt-6 space-y-2.5">
          {(Object.entries(q.options) as [string, string][]).map(([k, text]) => {
            const selected = answer === k
            return (
              <button
                key={k}
                role="radio"
                aria-checked={selected}
                onClick={() => onSelect(selected ? null : k)}
                className={cn(
                  'flex w-full items-start gap-3 rounded-lg border bg-card px-4 py-3 text-left transition-colors',
                  selected ? 'border-primary bg-primary-soft' : 'hover:border-primary/40 hover:bg-muted/50',
                )}
              >
                <span className={cn('mt-0.5 flex h-[18px] w-[18px] shrink-0 items-center justify-center rounded-full border-2', selected ? 'border-primary' : 'border-muted-foreground/40')}>
                  {selected && <span className="h-2 w-2 rounded-full bg-primary" />}
                </span>
                <span className="w-4 shrink-0 text-[13px] font-semibold text-muted-foreground">{k}</span>
                <RichText text={text} className="min-w-0 flex-1 text-[15px]" />
              </button>
            )
          })}
        </div>
        </>
      )}

      {practice && (
        <div className="mt-4 flex flex-wrap items-center gap-3">
          {practice.checked ? (
            <>
              <span className={cn('text-[13.5px] font-semibold', answer === q.correct_answer ? 'text-success' : 'text-danger')}>
                {answer === q.correct_answer ? 'Chính xác!' : 'Chưa đúng'}
              </span>
              <Button size="sm" onClick={practice.onRetry}>Chọn lại</Button>
            </>
          ) : (
            <Button variant="primary" size="sm" disabled={!answer} onClick={practice.onCheck}>Kiểm tra đáp án</Button>
          )}
        </div>
      )}
      {!practice?.checked && <p className="mt-4 text-[12px] text-muted-foreground">Phím tắt: chọn đáp án bằng A–D hoặc 1–4 · ← → chuyển câu · F đánh dấu · bấm lại đáp án để bỏ chọn.</p>}
    </div>
  )
}
