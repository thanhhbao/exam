export type OptionKey = 'A' | 'B' | 'C' | 'D' | 'E' | 'F'

export interface MultipleChoiceQuestion {
  id: string
  type: 'multiple_choice'
  question: string
  options: Partial<Record<OptionKey, string>>
  correct_answer: OptionKey
  explanation?: string
  points: number
}

export interface TestCase {
  args?: unknown[]
  kwargs?: Record<string, unknown>
  expected: unknown
  /** Hidden test cases are only run at grading time. */
  hidden?: boolean
}

export interface CodingQuestion {
  id: string
  type: 'coding'
  title: string
  description: string
  language: 'python'
  starter_code?: string
  entry_point?: string
  requirements?: string[]
  constraints?: string[]
  examples?: { input: string; output: string }[]
  test_cases?: TestCase[]
  reference_solution?: string
  explanation?: string
  points: number
}

export type Question = MultipleChoiceQuestion | CodingQuestion

export interface ExamModule {
  id: string
  title: string
  questions: Question[]
}

export interface Exam {
  id: string
  title: string
  description?: string
  duration_minutes: number
  difficulty?: string
  modules: ExamModule[]
}

export type ExamMode = 'exam' | 'practice'

/** In-progress attempt (persisted). */
export interface Session {
  examId: string
  answers: Record<string, string>
  flags: Record<string, boolean>
  currentId: string
  elapsedSec: number
  timed: boolean
  /** 'exam': timed, answers hidden until submit. 'practice': untimed, check answers as you go. */
  mode?: ExamMode
  /** Practice mode: questions whose answer was checked / revealed. */
  checked?: Record<string, boolean>
  startedAt: number
}

export interface TestOutcome {
  passed: boolean
  actual?: string
  error?: string
}

export type QStatus = 'correct' | 'incorrect' | 'unanswered' | 'grading' | 'manual'

export interface QResult {
  id: string
  moduleId: string
  type: Question['type']
  status: QStatus
  earned: number
  points: number
  /** false = cannot be auto-graded (no test cases); excluded from the score. */
  gradable: boolean
  answer?: string
  tests?: TestOutcome[]
  gradeError?: string
}

export interface ExamResult {
  exam: Exam
  submittedAt: number
  elapsedSec: number
  timed: boolean
  mode?: ExamMode
  answers: Record<string, string>
  questions: QResult[]
}

export type ReportCategory = 'wrong_question' | 'wrong_answer' | 'ambiguous' | 'wrong_explanation' | 'bad_test_case'

/** A locally stored "report a problem" entry for one question. */
export interface QuestionReport {
  examId: string
  examTitle: string
  questionId: string
  questionNumber: number
  type: Question['type']
  question: string
  correct_answer?: string
  categories: ReportCategory[]
  note: string
  createdAt: string
}
