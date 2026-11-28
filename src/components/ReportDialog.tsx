import { useEffect, useState } from 'react'
import { Modal } from '@/components/ui/dialog'
import { Button } from '@/components/ui/button'
import type { QuestionReport, ReportCategory } from '@/types'

const LABELS: Record<ReportCategory, string> = {
  wrong_question: 'Nội dung câu hỏi sai hoặc khó hiểu',
  wrong_answer: 'Đáp án đúng bị sai',
  ambiguous: 'Đáp án mơ hồ (có thể có nhiều đáp án đúng)',
  wrong_explanation: 'Giải thích chưa đúng',
  bad_test_case: 'Test case / code mẫu của câu lập trình không hợp lệ',
}

export function ReportDialog({ open, onOpenChange, label, isCoding, existing, onSave, onRemove }: {
  open: boolean
  onOpenChange: (o: boolean) => void
  label: string
  isCoding: boolean
  existing?: QuestionReport
  onSave: (categories: ReportCategory[], note: string) => void
  onRemove: () => void
}) {
  const [cats, setCats] = useState<ReportCategory[]>([])
  const [note, setNote] = useState('')

  useEffect(() => {
    if (open) { setCats(existing?.categories ?? []); setNote(existing?.note ?? '') }
  }, [open, existing])

  const options = (Object.keys(LABELS) as ReportCategory[]).filter((c) => isCoding || c !== 'bad_test_case')
  const toggle = (c: ReportCategory) => setCats((s) => (s.includes(c) ? s.filter((x) => x !== c) : [...s, c]))

  return (
    <Modal
      open={open}
      onOpenChange={onOpenChange}
      title={`Báo lỗi ${label}`}
      description="Báo cáo được lưu trên thiết bị này; bạn có thể xuất file JSON để gửi cho người sửa đề."
      footer={
        <>
          {existing && <Button variant="ghost" className="mr-auto text-danger" onClick={() => { onRemove(); onOpenChange(false) }}>Xóa báo lỗi</Button>}
          <Button variant="ghost" onClick={() => onOpenChange(false)}>Hủy</Button>
          <Button variant="primary" disabled={cats.length === 0 && !note.trim()} onClick={() => { onSave(cats, note.trim()); onOpenChange(false) }}>Lưu báo lỗi</Button>
        </>
      }
    >
      <div className="space-y-2">
        {options.map((c) => (
          <label key={c} className="flex cursor-pointer items-start gap-2.5 rounded-md border px-3 py-2 text-[13px] hover:bg-muted/50">
            <input type="checkbox" checked={cats.includes(c)} onChange={() => toggle(c)} className="mt-0.5 h-4 w-4 accent-[hsl(var(--primary))]" />
            {LABELS[c]}
          </label>
        ))}
        <textarea
          value={note}
          onChange={(e) => setNote(e.target.value)}
          placeholder="Mô tả thêm (không bắt buộc): vì sao bạn cho rằng có lỗi, đáp án bạn cho là đúng…"
          className="h-24 w-full resize-y rounded-md border bg-background p-2.5 text-[13px] outline-none focus:ring-2 focus:ring-primary/40"
        />
      </div>
    </Modal>
  )
}
