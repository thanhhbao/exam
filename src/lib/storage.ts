import type { Exam, ExamResult, QuestionReport, Session } from '@/types'

const K = { exams: 'aep:exams', session: 'aep:session', result: 'aep:result', reports: 'aep:reports' }

function read<T>(key: string, fallback: T): T {
  try {
    const raw = localStorage.getItem(key)
    return raw ? (JSON.parse(raw) as T) : fallback
  } catch {
    return fallback
  }
}
function write(key: string, value: unknown) {
  try {
    if (value === null) localStorage.removeItem(key)
    else localStorage.setItem(key, JSON.stringify(value))
  } catch (e) {
    console.warn('localStorage write failed', e)
  }
}

/** Exams shipped with the app: every src/data/exam-*.json. */
const bundledModules = import.meta.glob<Exam>('../data/exam-*.json', { eager: true, import: 'default' })
export const bundledExams: Exam[] = Object.keys(bundledModules).sort().map((k) => bundledModules[k])

/** Exams the user imported or edited (override bundled exams with the same id). */
export const loadExams = () => read<Exam[]>(K.exams, [])

/** Bundled + user exams, one entry per id; a user copy replaces the bundled one. */
export function mergeExams(user: Exam[]): Exam[] {
  const byId = new Map<string, Exam>()
  for (const e of bundledExams) byId.set(e.id, e)
  for (const e of user) byId.set(e.id, e)
  return [...byId.values()]
}
export const saveExams = (e: Exam[]) => write(K.exams, e)
export const loadSession = () => read<Session | null>(K.session, null)
export const saveSession = (s: Session | null) => write(K.session, s)
export const loadResult = () => read<ExamResult | null>(K.result, null)
export const saveResult = (r: ExamResult | null) => write(K.result, r)
export const loadReports = () => read<QuestionReport[]>(K.reports, [])
export const saveReports = (r: QuestionReport[]) => write(K.reports, r)
