import { useState } from 'react'
import { Clock, Download, FileJson, MoreHorizontal, Pencil, Plus, Trash2, Play, RotateCcw } from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Modal } from '@/components/ui/dialog'
import { Menu, MenuContent, MenuItem, MenuTrigger } from '@/components/ui/dropdown'
import { Logo, ThemeToggle } from '@/components/Logo'
import { countByType, formatTime } from '@/lib/utils'
import type { Exam, ExamMode, ExamResult, Session } from '@/types'
import { cn } from '@/lib/utils'

export function ExamList({ exams, session, result, bundledIds, overriddenIds, onStart, onResume, onDelete, onRestore, onAdd, onEdit, onViewResult }: {
  exams: Exam[]
  session: Session | null
  result: ExamResult | null
  bundledIds: Set<string>
  overriddenIds: Set<string>
  onRestore: (exam: Exam) => void
  onStart: (exam: Exam, mode: ExamMode) => void
  onResume: () => void
  onDelete: (exam: Exam) => void
  onAdd: () => void
  onEdit: (exam: Exam) => void
  onViewResult: () => void
}) {
  const [starting, setStarting] = useState<Exam | null>(null)
  const [mode, setMode] = useState<ExamMode>('exam')
  const [deleting, setDeleting] = useState<Exam | null>(null)

  const exportExam = (e: Exam) => {
    const url = URL.createObjectURL(new Blob([JSON.stringify(e, null, 2)], { type: 'application/json' }))
    const a = document.createElement('a')
    a.href = url
    a.download = `${e.id}.json`
    a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <div className="min-h-screen">
      <header className="sticky top-0 z-20 border-b bg-background/85 backdrop-blur">
        <div className="mx-auto flex h-14 max-w-5xl items-center justify-between px-4">
          <Logo />
          <div className="flex items-center gap-1.5">
            <ThemeToggle />
            <Button variant="primary" size="sm" onClick={onAdd}><Plus size={15} /> Thêm đề thi</Button>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-5xl px-4 pb-16 pt-10">
        <h1 className="text-2xl font-semibold tracking-tight">Luyện thi AI thực chiến</h1>
        <p className="mt-1 text-[15px] text-muted-foreground">Chọn đề thi để bắt đầu làm bài.</p>

        {exams.length === 0 ? (
          <div className="mt-8 flex flex-col items-center rounded-xl border border-dashed py-16 text-center">
            <FileJson size={28} className="text-muted-foreground" />
            <p className="mt-3 text-[15px] font-medium">Chưa có đề thi nào</p>
            <p className="mt-1 text-[13px] text-muted-foreground">Nhập một đề thi dạng JSON để bắt đầu.</p>
            <Button variant="primary" size="sm" className="mt-4" onClick={onAdd}><Plus size={15} /> Thêm đề thi</Button>
          </div>
        ) : (
          <div className="mt-8 grid gap-4 sm:grid-cols-2">
            {exams.map((exam) => {
              const c = countByType(exam)
              const inProgress = session?.examId === exam.id
              const hasResult = result?.exam.id === exam.id
              return (
                <article key={exam.id} className="flex flex-col rounded-xl border bg-card p-5 transition-colors hover:border-primary/40">
                  <div className="flex items-start justify-between gap-3">
                    <h2 className="text-[16px] font-semibold leading-snug">{exam.title}</h2>
                    <Menu>
                      <MenuTrigger asChild>
                        <Button variant="ghost" size="icon" className="-mr-2 -mt-1" aria-label="Tùy chọn"><MoreHorizontal size={16} /></Button>
                      </MenuTrigger>
                      <MenuContent>
                        <MenuItem onSelect={() => onEdit(exam)}><Pencil size={14} /> Chỉnh sửa JSON</MenuItem>
                        <MenuItem onSelect={() => exportExam(exam)}><Download size={14} /> Xuất JSON</MenuItem>
                        {!bundledIds.has(exam.id) && <MenuItem danger onSelect={() => setDeleting(exam)}><Trash2 size={14} /> Xóa đề thi</MenuItem>}
                        {overriddenIds.has(exam.id) && <MenuItem onSelect={() => onRestore(exam)}><RotateCcw size={14} /> Khôi phục bản gốc</MenuItem>}
                      </MenuContent>
                    </Menu>
                  </div>
                  {exam.description && <p className="mt-1 text-[13px] text-muted-foreground">{exam.description}</p>}
                  <p className="mt-3 flex flex-wrap items-center gap-x-1.5 text-[13px] font-medium">
                    {exam.difficulty && <span className="rounded-md bg-primary-soft px-1.5 py-0.5 text-primary">{exam.difficulty}</span>}
                    <span>{c.total} câu hỏi</span>
                    <span className="text-muted-foreground">·</span>
                    <span className="inline-flex items-center gap-1"><Clock size={13} className="text-muted-foreground" />{exam.duration_minutes} phút</span>
                  </p>
                  <p className="mt-1 text-[13px] text-muted-foreground">{c.mcq} câu trắc nghiệm · {c.coding} câu lập trình</p>

                  <div className="mt-5 flex items-center gap-2">
                    {inProgress ? (
                      <>
                        <Button variant="primary" size="sm" onClick={onResume}><Play size={14} /> Tiếp tục làm bài</Button>
                        <Button size="sm" onClick={() => { setMode(session!.mode ?? (session!.timed ? 'exam' : 'practice')); setStarting(exam) }}><RotateCcw size={14} /> Làm lại</Button>
                      </>
                    ) : (
                      <Button variant="primary" size="sm" onClick={() => { setMode('exam'); setStarting(exam) }}>Bắt đầu làm bài</Button>
                    )}
                    {inProgress && session && <span className="text-[12px] text-muted-foreground">Đã làm {formatTime(session.elapsedSec)}</span>}
                    {hasResult && !inProgress && (
                      <button onClick={onViewResult} className="ml-auto text-[12.5px] text-muted-foreground underline-offset-2 hover:text-foreground hover:underline">Xem kết quả gần nhất</button>
                    )}
                  </div>
                </article>
              )
            })}
          </div>
        )}
      </main>

      <Modal
        open={!!starting}
        onOpenChange={(o) => !o && setStarting(null)}
        title={starting?.title ?? ''}
        description="Chuẩn bị bắt đầu làm bài."
        footer={
          <>
            <Button variant="ghost" onClick={() => setStarting(null)}>Hủy</Button>
            <Button variant="primary" onClick={() => { const e = starting!; setStarting(null); onStart(e, mode) }}>Bắt đầu</Button>
          </>
        }
      >
        <div role="radiogroup" aria-label="Chế độ làm bài" className="space-y-2">
          {([
            ['exam', 'Chế độ thi (Exam Mode)', `Tính giờ ${starting?.duration_minutes} phút, tự động nộp khi hết giờ. Đáp án và giải thích chỉ hiện sau khi nộp bài.`],
            ['practice', 'Chế độ luyện tập (Practice Mode)', 'Không giới hạn thời gian. Kiểm tra từng câu ngay, xem giải thích; câu lập trình có thể chạy toàn bộ test và xem đáp án mẫu.'],
          ] as const).map(([m, title, desc]) => (
            <label key={m} className={cn('flex cursor-pointer items-start gap-3 rounded-lg border p-3', mode === m && 'border-primary bg-primary-soft')}>
              <input type="radio" name="mode" checked={mode === m} onChange={() => setMode(m)} className="mt-0.5 h-4 w-4 accent-[hsl(var(--primary))]" />
              <span className="text-[13px]">
                <span className="font-medium">{title}</span>
                <span className="block text-muted-foreground">{desc}</span>
              </span>
            </label>
          ))}
        </div>
        {session ? (
          <p className="mt-3 text-[12.5px] text-warn">Bài làm đang dở sẽ bị xóa khi bắt đầu lại.</p>
        ) : null}
      </Modal>

      <Modal
        open={!!deleting}
        onOpenChange={(o) => !o && setDeleting(null)}
        title="Xóa đề thi?"
        description={`"${deleting?.title}" sẽ bị xóa khỏi thiết bị này. Bạn có thể nhập lại từ file JSON.`}
        footer={
          <>
            <Button variant="ghost" onClick={() => setDeleting(null)}>Hủy</Button>
            <Button variant="danger" onClick={() => { onDelete(deleting!); setDeleting(null) }}>Xóa</Button>
          </>
        }
      />
    </div>
  )
}
