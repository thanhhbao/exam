import { X } from 'lucide-react'
import { cn } from '@/lib/utils'
import { Button } from '@/components/ui/button'

export interface NavItem { id: string; number: number; moduleId: string }

export function QuestionNav({ modules, items, currentId, isAnswered, flags, onGo }: {
  modules: { id: string; title: string }[]
  items: NavItem[]
  currentId: string
  isAnswered: (id: string) => boolean
  flags: Record<string, boolean>
  onGo: (id: string) => void
}) {
  return (
    <div className="space-y-5">
      {modules.map((m) => {
        const qs = items.filter((i) => i.moduleId === m.id)
        if (!qs.length) return null
        return (
          <section key={m.id}>
            <h3 className="mb-2 text-[12px] font-medium leading-snug text-muted-foreground">{m.title}</h3>
            <div className="flex flex-wrap gap-1.5">
              {qs.map((i) => {
                const answered = isAnswered(i.id)
                const current = i.id === currentId
                return (
                  <button
                    key={i.id}
                    onClick={() => onGo(i.id)}
                    aria-label={`Câu ${i.number}${answered ? ', đã trả lời' : ''}${flags[i.id] ? ', đã đánh dấu' : ''}`}
                    aria-current={current}
                    className={cn(
                      'relative h-8 w-8 rounded-md border text-[12px] font-medium tabular-nums transition-colors',
                      answered ? 'border-primary bg-primary text-primary-foreground' : 'bg-card hover:bg-muted',
                      current && 'ring-2 ring-primary ring-offset-2 ring-offset-card',
                    )}
                  >
                    {i.number}
                    {flags[i.id] && <span className="absolute -right-1 -top-1 h-2.5 w-2.5 rounded-full border-2 border-card bg-warn" />}
                  </button>
                )
              })}
            </div>
          </section>
        )
      })}
    </div>
  )
}

export function Legend() {
  const sw = 'inline-block h-3.5 w-3.5 rounded-[4px] border align-[-2px]'
  return (
    <ul className="grid grid-cols-2 gap-x-3 gap-y-1.5 text-[12px] text-muted-foreground">
      <li><span className={cn(sw, 'bg-card')} /> Chưa làm</li>
      <li><span className={cn(sw, 'border-primary bg-primary')} /> Đã trả lời</li>
      <li><span className={cn(sw, 'relative bg-card ring-2 ring-primary ring-offset-1 ring-offset-card')} /> Câu hiện tại</li>
      <li><span className="mr-1 inline-block h-2.5 w-2.5 rounded-full bg-warn" /> Cần xem lại</li>
    </ul>
  )
}

export function Sidebar({ open, overlay, onClose, answered, total, flagged, children }: {
  open: boolean
  overlay: boolean
  onClose: () => void
  answered: number
  total: number
  flagged: number
  children: React.ReactNode
}) {
  if (!open) return null
  const body = (
    <aside className={cn('flex w-72 shrink-0 flex-col border-l bg-card', overlay ? 'fixed inset-y-0 right-0 z-40 w-[min(20rem,88vw)] shadow-2xl' : 'h-full')}>
      <div className="flex h-11 shrink-0 items-center justify-between border-b px-4">
        <h2 className="text-[13px] font-semibold">Danh sách câu hỏi</h2>
        <Button variant="ghost" size="icon" onClick={onClose} aria-label="Thu gọn danh sách"><X size={15} /></Button>
      </div>
      <div className="scroll-thin min-h-0 flex-1 space-y-5 overflow-y-auto p-4">
        <div className="grid grid-cols-3 gap-2 text-center">
          <Stat label="Đã làm" value={answered} />
          <Stat label="Chưa làm" value={total - answered} />
          <Stat label="Đánh dấu" value={flagged} />
        </div>
        {children}
      </div>
      <div className="shrink-0 border-t p-4"><Legend /></div>
    </aside>
  )
  return overlay ? (
    <>
      <div className="fixed inset-0 z-30 bg-black/40" onClick={onClose} />
      {body}
    </>
  ) : body
}

function Stat({ label, value }: { label: string; value: number }) {
  return (
    <div className="rounded-md border bg-background py-1.5">
      <div className="text-[15px] font-semibold tabular-nums">{value}</div>
      <div className="text-[11px] text-muted-foreground">{label}</div>
    </div>
  )
}
