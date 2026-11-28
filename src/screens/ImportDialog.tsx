import { useEffect, useMemo, useRef, useState } from 'react'
import { AlertTriangle, CheckCircle2, Download, FileUp, XCircle } from 'lucide-react'
import { Modal } from '@/components/ui/dialog'
import { Button } from '@/components/ui/button'
import { validateExam } from '@/lib/validate'
import { countByType } from '@/lib/utils'
import type { Exam } from '@/types'
import sample from '@/data/sample-exam.json'

export function ImportDialog({ open, onOpenChange, existingIds, editing, onConfirm }: {
  open: boolean
  onOpenChange: (o: boolean) => void
  existingIds: string[]
  /** When set, the dialog edits this exam's JSON and replaces it on confirm. */
  editing?: Exam | null
  onConfirm: (exam: Exam, replaceId?: string) => void
}) {
  const [text, setText] = useState('')
  const [fileName, setFileName] = useState('')
  const fileRef = useRef<HTMLInputElement>(null)

  useEffect(() => {
    if (open) {
      setText(editing ? JSON.stringify(editing, null, 2) : '')
      setFileName('')
    }
  }, [open, editing])

  const parsed = useMemo(() => {
    if (!text.trim()) return null
    try {
      return validateExam(JSON.parse(text))
    } catch (e) {
      return { errors: [`JSON không hợp lệ: ${(e as Error).message}`], warnings: [] as string[], exam: undefined }
    }
  }, [text])

  const exam = parsed?.exam
  const overwrites = !!exam && existingIds.includes(exam.id) && exam.id !== editing?.id
  const stats = exam ? countByType(exam) : null

  const readFile = async (f: File | undefined) => {
    if (!f) return
    setFileName(f.name)
    setText(await f.text())
  }

  const downloadSample = () => {
    const url = URL.createObjectURL(new Blob([JSON.stringify(sample, null, 2)], { type: 'application/json' }))
    const a = document.createElement('a')
    a.href = url
    a.download = 'de-thi-mau.json'
    a.click()
    URL.revokeObjectURL(url)
  }

  return (
    <Modal
      open={open}
      onOpenChange={onOpenChange}
      title={editing ? 'Chỉnh sửa đề thi (JSON)' : 'Thêm đề thi'}
      description="Tải file JSON hoặc dán nội dung. Đề thi được kiểm tra cấu trúc trước khi nhập."
      className="max-w-2xl"
      footer={
        <>
          <Button variant="ghost" onClick={() => onOpenChange(false)}>Hủy</Button>
          <Button variant="primary" disabled={!exam} onClick={() => exam && (onConfirm(exam, editing?.id), onOpenChange(false))}>
            {editing ? 'Lưu thay đổi' : overwrites ? 'Ghi đè đề thi' : 'Nhập đề thi'}
          </Button>
        </>
      }
    >
      <div className="space-y-3">
        <div className="flex flex-wrap items-center gap-2">
          <input ref={fileRef} type="file" accept=".json,application/json" hidden onChange={(e) => { readFile(e.target.files?.[0]); e.target.value = '' }} />
          <Button size="sm" onClick={() => fileRef.current?.click()}><FileUp size={14} /> Tải file JSON</Button>
          <Button size="sm" variant="ghost" onClick={downloadSample}><Download size={14} /> Tải file mẫu</Button>
          {fileName && <span className="truncate text-[12px] text-muted-foreground">{fileName}</span>}
        </div>

        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          spellCheck={false}
          placeholder='Hoặc dán JSON vào đây… {"id": "exam-01", "title": "…", "modules": [...]}'
          className="scroll-thin h-48 w-full resize-y rounded-md border bg-background p-3 font-mono text-[12px] leading-relaxed outline-none focus:ring-2 focus:ring-primary/40"
        />

        {parsed && parsed.errors.length > 0 && (
          <div className="rounded-md border border-danger/40 bg-danger-soft p-3 text-[13px]">
            <div className="mb-1 flex items-center gap-1.5 font-medium text-danger"><XCircle size={14} /> {parsed.errors.length} lỗi cần sửa</div>
            <ul className="scroll-thin max-h-32 list-disc space-y-0.5 overflow-y-auto pl-5">
              {parsed.errors.map((e, i) => <li key={i}>{e}</li>)}
            </ul>
          </div>
        )}

        {exam && stats && (
          <div className="rounded-md border bg-muted/50 p-3 text-[13px]">
            <div className="mb-2 flex items-center gap-1.5 font-medium text-success"><CheckCircle2 size={14} /> Đề thi hợp lệ — xem trước</div>
            <div className="font-medium">{exam.title}</div>
            {exam.description && <div className="text-muted-foreground">{exam.description}</div>}
            <div className="mt-1 text-muted-foreground">
              {exam.difficulty ? `${exam.difficulty} · ` : ''}{stats.total} câu hỏi · {exam.duration_minutes} phút · {stats.mcq} trắc nghiệm · {stats.coding} lập trình
            </div>
            <ul className="mt-2 space-y-0.5">
              {exam.modules.map((m) => (
                <li key={m.id} className="flex justify-between gap-3"><span>{m.title}</span><span className="text-muted-foreground">{m.questions.length} câu</span></li>
              ))}
            </ul>
            {overwrites && <div className="mt-2 flex items-center gap-1.5 text-warn"><AlertTriangle size={14} /> Đã có đề với id "{exam.id}" — nhập sẽ ghi đè đề này.</div>}
          </div>
        )}

        {parsed && parsed.warnings.length > 0 && (
          <details className="text-[12px] text-muted-foreground">
            <summary className="cursor-pointer">{parsed.warnings.length} cảnh báo</summary>
            <ul className="scroll-thin mt-1 max-h-28 list-disc space-y-0.5 overflow-y-auto pl-5">{parsed.warnings.map((w, i) => <li key={i}>{w}</li>)}</ul>
          </details>
        )}

        <details className="text-[12px] text-muted-foreground">
          <summary className="cursor-pointer">Định dạng dữ liệu cho câu lập trình</summary>
          <div className="mt-1 space-y-1 leading-relaxed">
            <p>Mỗi test case: <code className="font-mono">{'{"args": [...], "kwargs": {...}, "expected": ..., "hidden": true}'}</code>. Test có <code className="font-mono">hidden</code> chỉ chạy khi chấm điểm.</p>
            <p>Để truyền kiểu đặc biệt: <code className="font-mono">{'{"$ndarray": [..]}'}</code>, <code className="font-mono">{'{"$dataframe": [{"col": 1}, ...]}'}</code>, <code className="font-mono">{'{"$series": [..]}'}</code>, <code className="font-mono">{'{"$tuple": [..]}'}</code>, <code className="font-mono">{'{"$set": [..]}'}</code>. Kết quả ndarray/DataFrame/Series được so sánh dưới dạng list / list các dòng. Số thực được so sánh với sai số 1e-6.</p>
            <p>Câu lập trình không có test case sẽ được đánh dấu "cần chấm thủ công" và không tính vào điểm.</p>
          </div>
        </details>
      </div>
    </Modal>
  )
}
