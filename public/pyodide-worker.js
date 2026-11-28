/* Isolated Web Worker that hosts Pyodide. The main thread enforces time limits
   by terminating this worker (see src/lib/pyRunner.ts). */
const PYODIDE_BASE = 'https://cdn.jsdelivr.net/pyodide/v0.27.2/full/'
let py = null

const HARNESS = `
import sys, io, json, math, linecache, traceback
from contextlib import redirect_stdout, redirect_stderr

_MAX = 20000

def _fmt(e):
    frames = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == '<user>']
    lines = []
    if frames:
        lines.append('Traceback (most recent call last):')
        lines += traceback.format_list(frames)
    lines += traceback.format_exception_only(type(e), e)
    return ''.join(lines).rstrip()

def _exec(code, g):
    linecache.cache['<user>'] = (len(code), None, code.splitlines(True), '<user>')
    exec(compile(code, '<user>', 'exec'), g)

def _safe(x):
    if isinstance(x, float):
        return x if math.isfinite(x) else ('NaN' if x != x else ('Infinity' if x > 0 else '-Infinity'))
    if isinstance(x, list): return [_safe(i) for i in x]
    if isinstance(x, dict): return {k: _safe(v) for k, v in x.items()}
    return x

def _plain(x):
    np = sys.modules.get('numpy'); pd = sys.modules.get('pandas')
    if pd is not None:
        if isinstance(x, pd.DataFrame): return _plain(x.to_dict('records'))
        if isinstance(x, (pd.Series, pd.Index)): return _plain(x.tolist())
    if np is not None:
        if isinstance(x, np.ndarray): return _plain(x.tolist())
        if isinstance(x, np.generic): return _plain(x.item())
    if x is None or isinstance(x, (bool, int, str)): return x
    if isinstance(x, float): return x
    if isinstance(x, (list, tuple)): return [_plain(i) for i in x]
    if isinstance(x, (set, frozenset)): return sorted((_plain(i) for i in x), key=repr)
    if isinstance(x, dict): return {str(k): _plain(v) for k, v in x.items()}
    return repr(x)

def _eq(a, b):
    if isinstance(a, bool) or isinstance(b, bool): return isinstance(a, bool) and isinstance(b, bool) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if a != a and b != b: return True
        return math.isclose(a, b, rel_tol=1e-6, abs_tol=1e-9)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_eq(i, j) for i, j in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_eq(a[k], b[k]) for k in a)
    return a == b

def _decode(v):
    if isinstance(v, dict):
        if len(v) == 1:
            (k, val), = v.items()
            if k == '$dataframe':
                import pandas as pd
                return pd.DataFrame(val)
            if k == '$series':
                import pandas as pd
                return pd.Series(val)
            if k == '$ndarray':
                import numpy as np
                return np.array(val)
            if k == '$tuple': return tuple(_decode(i) for i in val)
            if k == '$set': return set(_decode(i) for i in val)
        return {k: _decode(x) for k, x in v.items()}
    if isinstance(v, list): return [_decode(i) for i in v]
    return v

def aep_run(code):
    buf = io.StringIO(); err = None
    g = {'__name__': '__main__'}
    with redirect_stdout(buf), redirect_stderr(buf):
        try: _exec(code, g)
        except BaseException as e: err = _fmt(e)
    out = buf.getvalue()
    if len(out) > _MAX: out = out[:_MAX] + '\\n… (đã cắt bớt output)'
    return json.dumps({'stdout': out, 'error': err})

def aep_test(code, entry, tests_json):
    tests = json.loads(tests_json)
    g = {'__name__': '__main__'}
    sink = io.StringIO()
    try:
        with redirect_stdout(sink), redirect_stderr(sink): _exec(code, g)
    except BaseException as e:
        return json.dumps([{'passed': False, 'error': _fmt(e)} for _ in tests])
    fn = g.get(entry)
    if not callable(fn):
        return json.dumps([{'passed': False, 'error': 'Chưa định nghĩa hàm \`%s\`.' % entry} for _ in tests])
    res = []
    for t in tests:
        try:
            args = [_decode(a) for a in t.get('args', [])]
            kwargs = {k: _decode(v) for k, v in (t.get('kwargs') or {}).items()}
            with redirect_stdout(sink), redirect_stderr(sink): actual = fn(*args, **kwargs)
            plain = _plain(actual)
            expected = _plain(_decode(t['expected']))
            res.append({'passed': bool(_eq(plain, expected)), 'actual': json.dumps(_safe(plain), ensure_ascii=False, default=str)[:2000]})
        except BaseException as e:
            res.append({'passed': False, 'error': _fmt(e)})
    return json.dumps(res)
`

async function init() {
  if (py) return
  importScripts(PYODIDE_BASE + 'pyodide.js')
  py = await loadPyodide({ indexURL: PYODIDE_BASE })
  py.runPython(HARNESS)
}

self.onmessage = async (e) => {
  const { id, type, payload } = e.data
  try {
    if (type === 'init') {
      await init()
      self.postMessage({ id, ok: true })
    } else if (type === 'prepare') {
      await py.loadPackagesFromImports(payload.code)
      if (payload.packages && payload.packages.length) await py.loadPackage(payload.packages)
      self.postMessage({ id, ok: true })
    } else if (type === 'run') {
      const out = py.globals.get('aep_run')(payload.code)
      self.postMessage({ id, ok: true, data: JSON.parse(out) })
    } else if (type === 'test') {
      const out = py.globals.get('aep_test')(payload.code, payload.entry, JSON.stringify(payload.tests))
      self.postMessage({ id, ok: true, data: JSON.parse(out) })
    }
  } catch (err) {
    self.postMessage({ id, ok: false, error: String(err && err.message ? err.message : err) })
  }
}
