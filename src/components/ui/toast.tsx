import { createContext, useCallback, useContext, useState, type ReactNode } from 'react'
import { CheckCircle2, AlertCircle } from 'lucide-react'

type T = { id: number; text: string; kind: 'ok' | 'err' }
const Ctx = createContext<(text: string, kind?: T['kind']) => void>(() => {})
export const useToast = () => useContext(Ctx)

export function ToastProvider({ children }: { children: ReactNode }) {
  const [items, setItems] = useState<T[]>([])
  const push = useCallback((text: string, kind: T['kind'] = 'ok') => {
    const id = Date.now() + Math.random()
    setItems((s) => [...s, { id, text, kind }])
    setTimeout(() => setItems((s) => s.filter((i) => i.id !== id)), 2600)
  }, [])
  return (
    <Ctx.Provider value={push}>
      {children}
      <div className="pointer-events-none fixed bottom-4 left-1/2 z-[60] flex -translate-x-1/2 flex-col gap-2" role="status" aria-live="polite">
        {items.map((t) => (
          <div key={t.id} className="flex items-center gap-2 rounded-lg border bg-card px-3.5 py-2 text-[13px] shadow-lg">
            {t.kind === 'ok' ? <CheckCircle2 size={15} className="text-success" /> : <AlertCircle size={15} className="text-danger" />}
            {t.text}
          </div>
        ))}
      </div>
    </Ctx.Provider>
  )
}
