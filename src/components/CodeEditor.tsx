import { useEffect, useRef, useState } from 'react'
import Editor, { type OnMount } from '@monaco-editor/react'

interface Props {
  value: string
  onChange: (v: string) => void
  dark: boolean
  readOnly?: boolean
  onRun?: () => void
  onSave?: () => void
}

/** Monaco editor with a plain textarea fallback if Monaco's CDN bundle can't load (offline). */
export function CodeEditor({ value, onChange, dark, readOnly, onRun, onSave }: Props) {
  const [mounted, setMounted] = useState(false)
  const [failed, setFailed] = useState(false)
  const run = useRef(onRun)
  const save = useRef(onSave)
  run.current = onRun
  save.current = onSave

  useEffect(() => {
    const t = setTimeout(() => setFailed((f) => f || !mounted), 12000)
    return () => clearTimeout(t)
  }, [mounted])

  const onMount: OnMount = (editor, monaco) => {
    setMounted(true)
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, () => run.current?.())
    editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.KeyS, () => save.current?.())
  }

  if (failed && !mounted) {
    return (
      <textarea
        value={value}
        onChange={(e) => onChange(e.target.value)}
        readOnly={readOnly}
        spellCheck={false}
        onKeyDown={(e) => {
          if (e.key === 'Tab') {
            e.preventDefault()
            const t = e.currentTarget
            const s = t.selectionStart
            onChange(t.value.slice(0, s) + '    ' + t.value.slice(t.selectionEnd))
            requestAnimationFrame(() => (t.selectionStart = t.selectionEnd = s + 4))
          } else if ((e.metaKey || e.ctrlKey) && e.key === 'Enter') run.current?.()
        }}
        className="h-full w-full resize-none bg-card p-3 font-mono text-[13px] leading-relaxed outline-none"
      />
    )
  }

  return (
    <Editor
      height="100%"
      language="python"
      theme={dark ? 'vs-dark' : 'light'}
      value={value}
      onChange={(v) => onChange(v ?? '')}
      onMount={onMount}
      loading={<div className="p-4 text-[13px] text-muted-foreground">Đang tải trình soạn thảo…</div>}
      options={{
        readOnly,
        fontFamily: '"JetBrains Mono Variable", ui-monospace, monospace',
        fontSize: 13,
        lineNumbers: 'on',
        minimap: { enabled: false },
        tabSize: 4,
        insertSpaces: true,
        detectIndentation: false,
        autoIndent: 'full',
        scrollBeyondLastLine: false,
        automaticLayout: true,
        padding: { top: 10, bottom: 10 },
        renderLineHighlight: 'line',
        overviewRulerLanes: 0,
        wordWrap: 'on',
      }}
    />
  )
}
