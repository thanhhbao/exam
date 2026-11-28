import type { TestCase, TestOutcome } from '@/types'

export interface RunOutput {
  stdout: string
  error: string | null
}

export class PyTimeoutError extends Error {}

type Pending = { resolve: (v: any) => void; reject: (e: Error) => void }

const INIT_TIMEOUT = 180_000 // first download of Pyodide
const PREPARE_TIMEOUT = 180_000 // numpy / pandas download
export const RUN_TIMEOUT = 8_000
export const TEST_TIMEOUT = 5_000

class PyRunner {
  private worker: Worker | null = null
  private ready: Promise<void> | null = null
  private pending = new Map<number, Pending>()
  private seq = 0
  private queue: Promise<unknown> = Promise.resolve()

  /** Serialise all work so one worker never interleaves jobs. */
  private enqueue<T>(job: () => Promise<T>): Promise<T> {
    const next = this.queue.then(job, job)
    this.queue = next.catch(() => undefined)
    return next
  }

  private spawn() {
    const w = new Worker(`${import.meta.env.BASE_URL}pyodide-worker.js`)
    w.onmessage = (e: MessageEvent) => {
      const p = this.pending.get(e.data.id)
      if (!p) return
      this.pending.delete(e.data.id)
      e.data.ok ? p.resolve(e.data.data) : p.reject(new Error(e.data.error || 'Lỗi không xác định'))
    }
    w.onerror = (e) => this.kill(new Error(e.message || 'Worker bị lỗi'))
    this.worker = w
  }

  /** Hard-stop the worker (used for timeouts); a fresh one is created on next use. */
  private kill(reason: Error) {
    this.worker?.terminate()
    this.worker = null
    this.ready = null
    for (const p of this.pending.values()) p.reject(reason)
    this.pending.clear()
  }

  private call<T>(type: string, payload: unknown, timeoutMs: number): Promise<T> {
    return new Promise<T>((resolve, reject) => {
      if (!this.worker) this.spawn()
      const id = ++this.seq
      const timer = setTimeout(() => {
        this.kill(new PyTimeoutError(`Quá thời gian cho phép (${Math.round(timeoutMs / 1000)} giây). Có thể code của bạn có vòng lặp vô hạn.`))
      }, timeoutMs)
      this.pending.set(id, {
        resolve: (v) => { clearTimeout(timer); resolve(v) },
        reject: (e) => { clearTimeout(timer); reject(e) },
      })
      this.worker!.postMessage({ id, type, payload })
    })
  }

  private async ensure(onStatus?: (s: string) => void) {
    if (!this.ready) {
      onStatus?.('Đang khởi tạo Python (Pyodide) — lần đầu có thể mất vài giây…')
      this.ready = this.call<void>('init', {}, INIT_TIMEOUT)
      this.ready.catch(() => { this.ready = null })
    }
    await this.ready
  }

  private async prepare(code: string, extraText: string, onStatus?: (s: string) => void) {
    const packages: string[] = []
    const all = code + '\n' + extraText
    if (/\bnumpy\b|\$ndarray/.test(all)) packages.push('numpy')
    if (/\bpandas\b|\$dataframe|\$series/.test(all)) packages.push('pandas')
    onStatus?.(packages.length ? `Đang tải thư viện: ${packages.join(', ')}…` : 'Đang chuẩn bị môi trường…')
    await this.call('prepare', { code, packages }, PREPARE_TIMEOUT)
  }

  run(code: string, onStatus?: (s: string) => void): Promise<RunOutput> {
    return this.enqueue(async () => {
      await this.ensure(onStatus)
      await this.prepare(code, '', onStatus)
      onStatus?.('Đang chạy…')
      return this.call<RunOutput>('run', { code }, RUN_TIMEOUT)
    })
  }

  /** Execute test cases one by one, each with its own time limit. */
  test(code: string, entry: string, tests: TestCase[], onStatus?: (s: string) => void): Promise<TestOutcome[]> {
    return this.enqueue(async () => {
      await this.ensure(onStatus)
      await this.prepare(code, JSON.stringify(tests), onStatus)
      const out: TestOutcome[] = []
      for (let i = 0; i < tests.length; i++) {
        onStatus?.(`Đang chạy test ${i + 1}/${tests.length}…`)
        try {
          const [r] = await this.call<TestOutcome[]>('test', { code, entry, tests: [tests[i]] }, TEST_TIMEOUT)
          out.push(r)
          // A fresh worker was killed? ready is null and re-ensured on next iteration.
        } catch (e) {
          if (e instanceof PyTimeoutError) {
            out.push({ passed: false, error: e.message })
            await this.ensure(onStatus)
            await this.prepare(code, JSON.stringify(tests), onStatus)
          } else throw e
        }
      }
      return out
    })
  }
}

export const pyRunner = new PyRunner()
