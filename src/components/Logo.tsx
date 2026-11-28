import { Sun, Moon } from 'lucide-react'
import { useEffect, useState } from 'react'
import { Button } from '@/components/ui/button'

export function Logo({ onClick }: { onClick?: () => void }) {
  return (
    <button onClick={onClick} className="flex items-center gap-2 font-semibold tracking-tight" aria-label="AI Exam Prep">
      <img src="/favicon.svg" alt="" className="h-6 w-6" />
      <span className="text-[15px]">AI Exam Prep</span>
    </button>
  )
}

export function ThemeToggle() {
  const [dark, setDark] = useState(() => document.documentElement.classList.contains('dark'))
  useEffect(() => {
    document.documentElement.classList.toggle('dark', dark)
    try { localStorage.setItem('aep:theme', dark ? 'dark' : 'light') } catch { /* ignore */ }
  }, [dark])
  return (
    <Button variant="ghost" size="icon" onClick={() => setDark((d) => !d)} aria-label="Đổi giao diện sáng/tối" title={dark ? 'Giao diện sáng' : 'Giao diện tối'}>
      {dark ? <Sun size={16} /> : <Moon size={16} />}
    </Button>
  )
}
