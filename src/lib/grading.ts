import type { Exam, ExamResult, QResult } from '@/types'
import { isCodeAnswered } from './utils'
import { pyRunner } from './pyRunner'

/** Grade MCQ instantly; coding questions with tests start as "grading". */
export function buildResult(exam: Exam, answers: Record<string, string>, elapsedSec: number, timed: boolean): ExamResult {
  const questions: QResult[] = []
  for (const m of exam.modules) {
    for (const q of m.questions) {
      const base = { id: q.id, moduleId: m.id, type: q.type, points: q.points, answer: answers[q.id], gradable: true }
      if (q.type === 'multiple_choice') {
        const a = answers[q.id]
        const status = !a ? 'unanswered' : a === q.correct_answer ? 'correct' : 'incorrect'
        questions.push({ ...base, status, earned: status === 'correct' ? q.points : 0 })
      } else {
        const answered = isCodeAnswered(answers[q.id], q.starter_code)
        const gradable = !!q.entry_point && (q.test_cases?.length ?? 0) > 0
        const status = !gradable ? (answered ? 'manual' : 'unanswered') : answered ? 'grading' : 'unanswered'
        questions.push({ ...base, gradable, status, earned: 0 })
      }
    }
  }
  return { exam, submittedAt: Date.now(), elapsedSec, timed, answers, questions }
}

/** Run all pending coding questions through Pyodide. Calls onUpdate after each. */
export async function gradeCoding(result: ExamResult, onUpdate: (qr: QResult) => void, onStatus?: (s: string) => void) {
  const byId = new Map(result.exam.modules.flatMap((m) => m.questions).map((q) => [q.id, q]))
  for (const qr of result.questions) {
    if (qr.status !== 'grading') continue
    const q = byId.get(qr.id)
    if (!q || q.type !== 'coding') continue
    try {
      onStatus?.(`Đang chấm: ${q.title}`)
      const tests = q.test_cases ?? []
      const outcomes = await pyRunner.test(result.answers[q.id] ?? '', q.entry_point!, tests, onStatus)
      const passed = outcomes.filter((o) => o.passed).length
      const earned = Math.round((q.points * passed * 1000) / tests.length) / 1000
      onUpdate({ ...qr, tests: outcomes, earned, status: passed === tests.length ? 'correct' : 'incorrect' })
    } catch (e) {
      // Environment failure (e.g. offline, Pyodide unavailable): do not invent a score.
      onUpdate({ ...qr, gradable: false, status: 'manual', earned: 0, gradeError: e instanceof Error ? e.message : String(e) })
    }
  }
}

export interface Totals {
  earned: number
  possible: number
  score: number
  correct: number
  incorrect: number
  unanswered: number
  manual: number
  grading: number
  codingEarned: number
  codingPossible: number
}

const round1 = (n: number) => Math.round(n * 10) / 10

export function totals(qs: QResult[]): Totals {
  const t: Totals = { earned: 0, possible: 0, score: 0, correct: 0, incorrect: 0, unanswered: 0, manual: 0, grading: 0, codingEarned: 0, codingPossible: 0 }
  for (const q of qs) {
    switch (q.status) {
      case 'correct': t.correct++; break
      case 'incorrect': t.incorrect++; break
      case 'unanswered': t.unanswered++; break
      case 'manual': t.manual++; break
      case 'grading': t.grading++; break
    }
    // Non-gradable and still-grading questions never contribute a score.
    if (q.gradable && q.status !== 'grading') {
      t.possible += q.points
      t.earned += q.earned
      if (q.type === 'coding') { t.codingPossible += q.points; t.codingEarned += q.earned }
    }
  }
  t.score = t.possible > 0 ? round1((t.earned / t.possible) * 100) : 0
  return t
}
