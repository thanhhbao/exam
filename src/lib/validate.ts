import type { Exam, ExamModule, Question, TestCase } from '@/types'

export interface ValidationOutcome {
  exam?: Exam
  errors: string[]
  warnings: string[]
}

const isObj = (v: unknown): v is Record<string, unknown> => typeof v === 'object' && v !== null && !Array.isArray(v)
const isStr = (v: unknown): v is string => typeof v === 'string' && v.trim() !== ''
const OPTION_KEYS = ['A', 'B', 'C', 'D', 'E', 'F']

export function validateExam(input: unknown): ValidationOutcome {
  const errors: string[] = []
  const warnings: string[] = []
  const fail = (m: string) => errors.push(m)

  if (!isObj(input)) return { errors: ['Dữ liệu gốc phải là một JSON object.'], warnings }

  if (!isStr(input.id)) fail('Thiếu "id" (chuỗi) của đề thi.')
  if (!isStr(input.title)) fail('Thiếu "title" (chuỗi) của đề thi.')
  const dur = input.duration_minutes
  if (typeof dur !== 'number' || !Number.isFinite(dur) || dur <= 0) fail('"duration_minutes" phải là số dương.')
  if (input.description !== undefined && typeof input.description !== 'string') fail('"description" phải là chuỗi.')
  if (input.difficulty !== undefined && typeof input.difficulty !== 'string') fail('"difficulty" phải là chuỗi.')
  if (!Array.isArray(input.modules) || input.modules.length === 0) {
    fail('"modules" phải là mảng có ít nhất 1 module.')
    return { errors, warnings }
  }

  const seenQ = new Set<string>()
  const seenM = new Set<string>()
  const modules: ExamModule[] = []

  input.modules.forEach((m, mi) => {
    const mp = `modules[${mi}]`
    if (!isObj(m)) return fail(`${mp}: phải là object.`)
    if (!isStr(m.id)) fail(`${mp}: thiếu "id".`)
    else if (seenM.has(m.id)) fail(`${mp}: module id "${m.id}" bị trùng.`)
    else seenM.add(m.id)
    if (!isStr(m.title)) fail(`${mp}: thiếu "title".`)
    if (!Array.isArray(m.questions)) return fail(`${mp}: "questions" phải là mảng.`)
    if (m.questions.length === 0) warnings.push(`${mp} ("${String(m.title)}") chưa có câu hỏi nào.`)

    const questions: Question[] = []
    m.questions.forEach((q, qi) => {
      const p = `${mp}.questions[${qi}]`
      if (!isObj(q)) return fail(`${p}: phải là object.`)
      const label = isStr(q.id) ? `${p} (${q.id})` : p
      if (!isStr(q.id)) fail(`${p}: thiếu "id".`)
      else if (seenQ.has(q.id)) fail(`${label}: id câu hỏi bị trùng.`)
      else seenQ.add(q.id)

      let points = 1
      if (q.points !== undefined) {
        if (typeof q.points !== 'number' || !Number.isFinite(q.points) || q.points <= 0) fail(`${label}: "points" phải là số dương.`)
        else points = q.points
      } else warnings.push(`${label}: không có "points", dùng mặc định 1.`)

      if (q.type === 'multiple_choice') {
        if (!isStr(q.question)) fail(`${label}: thiếu "question".`)
        if (!isObj(q.options)) return fail(`${label}: "options" phải là object dạng {"A": "...", ...}.`)
        const keys = Object.keys(q.options)
        if (keys.length < 2) fail(`${label}: cần ít nhất 2 đáp án.`)
        for (const k of keys) {
          if (!OPTION_KEYS.includes(k)) fail(`${label}: khoá đáp án "${k}" không hợp lệ (chỉ A–F).`)
          else if (typeof q.options[k] !== 'string') fail(`${label}: đáp án "${k}" phải là chuỗi.`)
        }
        if (!isStr(q.correct_answer) || !keys.includes(q.correct_answer)) fail(`${label}: "correct_answer" phải là một trong ${keys.join(', ') || '(không có)'}.`)
        if (q.explanation === undefined) warnings.push(`${label}: thiếu "explanation".`)
        questions.push({ ...(q as object), points } as Question)
      } else if (q.type === 'coding') {
        if (!isStr(q.title)) fail(`${label}: thiếu "title".`)
        if (!isStr(q.description)) fail(`${label}: thiếu "description".`)
        if (q.language !== undefined && q.language !== 'python') fail(`${label}: chỉ hỗ trợ language "python".`)
        const tcs = q.test_cases
        if (tcs !== undefined) {
          if (!Array.isArray(tcs)) fail(`${label}: "test_cases" phải là mảng.`)
          else tcs.forEach((t, ti) => {
            if (!isObj(t) || !('expected' in t)) fail(`${label}.test_cases[${ti}]: cần có "expected".`)
            else if (t.args !== undefined && !Array.isArray(t.args)) fail(`${label}.test_cases[${ti}]: "args" phải là mảng.`)
          })
        }
        const hasTests = Array.isArray(tcs) && tcs.length > 0
        if (hasTests && !isStr(q.entry_point)) fail(`${label}: có "test_cases" thì phải có "entry_point".`)
        if (!hasTests) warnings.push(`${label}: không có test case — câu này sẽ được đánh dấu "cần chấm thủ công" và không tính vào điểm.`)
        if (q.reference_solution === undefined) warnings.push(`${label}: thiếu "reference_solution".`)
        questions.push({ ...(q as object), language: 'python', points, test_cases: tcs as TestCase[] | undefined } as Question)
      } else {
        fail(`${label}: "type" phải là "multiple_choice" hoặc "coding" (nhận: ${JSON.stringify(q.type)}).`)
      }
    })
    modules.push({ id: String(m.id), title: String(m.title), questions })
  })

  const total = modules.reduce((n, m) => n + m.questions.length, 0)
  if (total === 0 && errors.length === 0) fail('Đề thi không có câu hỏi nào.')
  if (errors.length) return { errors, warnings }

  return {
    errors,
    warnings,
    exam: {
      id: String(input.id),
      title: String(input.title),
      description: input.description as string | undefined,
      difficulty: input.difficulty as string | undefined,
      duration_minutes: dur as number,
      modules,
    },
  }
}
