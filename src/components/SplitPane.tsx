import { useRef, useState, type ReactNode } from 'react'
import { cn } from '@/lib/utils'

/** Two resizable panes. `ratio` is the fraction taken by the first pane. */
export function SplitPane({ direction, a, b, initial = 0.45, min = 0.2, storageKey }: {
  direction: 'horizontal' | 'vertical'
  a: ReactNode
  b: ReactNode
  initial?: number
  min?: number
  storageKey?: string
}) {
  const ref = useRef<HTMLDivElement>(null)
  const [ratio, setRatio] = useState(() => {
    try {
      const v = storageKey ? parseFloat(localStorage.getItem(storageKey) ?? '') : NaN
      return Number.isFinite(v) ? v : initial
    } catch { return initial }
  })
  const [dragging, setDragging] = useState(false)
  const horiz = direction === 'horizontal'

  const onDown = (e: React.PointerEvent) => {
    e.preventDefault()
    ;(e.target as HTMLElement).setPointerCapture(e.pointerId)
    setDragging(true)
  }
  const onMove = (e: React.PointerEvent) => {
    if (!dragging || !ref.current) return
    const r = ref.current.getBoundingClientRect()
    const v = horiz ? (e.clientX - r.left) / r.width : (e.clientY - r.top) / r.height
    setRatio(Math.min(1 - min, Math.max(min, v)))
  }
  const onUp = () => {
    setDragging(false)
    try { if (storageKey) localStorage.setItem(storageKey, String(ratio)) } catch { /* ignore */ }
  }
  const nudge = (d: number) => setRatio((r) => Math.min(1 - min, Math.max(min, r + d)))

  return (
    <div ref={ref} className={cn('flex h-full w-full min-h-0 min-w-0', horiz ? 'flex-row' : 'flex-col', dragging && 'select-none')}>
      <div className="min-h-0 min-w-0 overflow-hidden" style={{ flexBasis: `${ratio * 100}%`, flexGrow: 0, flexShrink: 0 }}>{a}</div>
      <div
        role="separator"
        tabIndex={0}
        aria-orientation={horiz ? 'vertical' : 'horizontal'}
        onPointerDown={onDown}
        onPointerMove={onMove}
        onPointerUp={onUp}
        onKeyDown={(e) => {
          const k = horiz ? ['ArrowLeft', 'ArrowRight'] : ['ArrowUp', 'ArrowDown']
          if (e.key === k[0]) nudge(-0.02)
          if (e.key === k[1]) nudge(0.02)
        }}
        className={cn(
          'group relative shrink-0 bg-border transition-colors hover:bg-primary/60 focus-visible:bg-primary/60 focus-visible:outline-none',
          horiz ? 'w-px cursor-col-resize' : 'h-px cursor-row-resize', dragging && 'bg-primary',
        )}
      >
        <span className={cn('absolute z-10', horiz ? '-left-1.5 -right-1.5 inset-y-0' : '-top-1.5 -bottom-1.5 inset-x-0')} />
      </div>
      <div className="min-h-0 min-w-0 flex-1 overflow-hidden">{b}</div>
    </div>
  )
}
