import { clsx, type ClassValue } from 'clsx'
import { twMerge } from 'tailwind-merge'

export const cn = (...i: ClassValue[]) => twMerge(clsx(i))

export function formatTime(totalSec: number) {
  const s = Math.max(0, Math.floor(totalSec))
  const h = Math.floor(s / 3600)
  const m = Math.floor((s % 3600) / 60)
  const sec = s % 60
  const mm = String(m).padStart(2, '0')
  const ss = String(sec).padStart(2, '0')
  return h > 0 ? `${h}:${mm}:${ss}` : `${mm}:${ss}`
}

export function formatDuration(sec: number) {
  const m = Math.floor(sec / 60)
  const s = Math.floor(sec % 60)
  return m > 0 ? `${m} phút ${s} giây` : `${s} giây`
}

export function flattenQuestions(exam: import('@/types').Exam) {
  let n = 0
  return exam.modules.flatMap((m, mi) =>
    m.questions.map((q) => ({ q, moduleId: m.id, moduleTitle: m.title, moduleIndex: mi, number: ++n })),
  )
}

export function countByType(exam: import('@/types').Exam) {
  let mcq = 0
  let coding = 0
  for (const m of exam.modules) for (const q of m.questions) q.type === 'coding' ? coding++ : mcq++
  return { mcq, coding, total: mcq + coding }
}

export function isCodeAnswered(code: string | undefined, starter?: string) {
  const c = (code ?? '').trim()
  return c !== '' && c !== (starter ?? '').trim()
}
