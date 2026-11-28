import { Fragment, useMemo } from 'react'
import katex from 'katex'
import { cn } from '@/lib/utils'

function math(src: string, display: boolean) {
  return katex.renderToString(src, { displayMode: display, throwOnError: false, strict: 'ignore', trust: false, output: 'html' })
}

/** Inline: `code`, **bold**, $math$. */
function Inline({ text }: { text: string }) {
  const parts = text.split(/(`[^`\n]+`|\$[^$\n]+\$|\*\*[^*\n]+\*\*)/g)
  return (
    <>
      {parts.map((p, i) => {
        if (!p) return null
        if (p.startsWith('`') && p.endsWith('`') && p.length > 2)
          return <code key={i} className="rounded bg-muted px-1 py-0.5 font-mono text-[0.86em]">{p.slice(1, -1)}</code>
        if (p.startsWith('$') && p.endsWith('$') && p.length > 2)
          return <span key={i} dangerouslySetInnerHTML={{ __html: math(p.slice(1, -1), false) }} />
        if (p.startsWith('**') && p.endsWith('**') && p.length > 4) return <strong key={i}>{p.slice(2, -2)}</strong>
        return <Fragment key={i}>{p}</Fragment>
      })}
    </>
  )
}

type Block = { kind: 'code'; text: string } | { kind: 'display'; text: string } | { kind: 'text'; text: string }

function parse(src: string): Block[] {
  const out: Block[] = []
  const re = /```[a-zA-Z]*\n?([\s\S]*?)```|\$\$([\s\S]+?)\$\$/g
  let last = 0
  let m: RegExpExecArray | null
  while ((m = re.exec(src))) {
    if (m.index > last) out.push({ kind: 'text', text: src.slice(last, m.index) })
    if (m[1] !== undefined) out.push({ kind: 'code', text: m[1].replace(/\n$/, '') })
    else out.push({ kind: 'display', text: m[2] })
    last = m.index + m[0].length
  }
  if (last < src.length) out.push({ kind: 'text', text: src.slice(last) })
  return out
}

export function CodeBlock({ code, className }: { code: string; className?: string }) {
  return (
    <pre className={cn('scroll-thin my-2 overflow-x-auto rounded-md border bg-muted px-3 py-2.5 font-mono text-[12.5px] leading-relaxed', className)}>
      <code>{code}</code>
    </pre>
  )
}

/** Renders text with ```code``` blocks, $inline$ / $$display$$ KaTeX, `code` and **bold**. */
export function RichText({ text, className }: { text: string; className?: string }) {
  const blocks = useMemo(() => parse(text), [text])
  return (
    <div className={cn('leading-relaxed', className)}>
      {blocks.map((b, i) => {
        if (b.kind === 'code') return <CodeBlock key={i} code={b.text} />
        if (b.kind === 'display') return <div key={i} dangerouslySetInnerHTML={{ __html: math(b.text, true) }} />
        return b.text.split(/\n{2,}/).map((para, j) =>
          para.trim() ? (
            <p key={`${i}-${j}`} className="whitespace-pre-wrap [&:not(:first-child)]:mt-2.5">
              <Inline text={para.replace(/^\n+|\n+$/g, '')} />
            </p>
          ) : null,
        )
      })}
    </div>
  )
}
