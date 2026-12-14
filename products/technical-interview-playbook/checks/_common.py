"""Shared helpers for the Playbook checks: load a chapter, assert numbers appear in the printed answer, assert that a
walk-through balances, and run structural checks (ids in order, levels, no em dashes, no banker claims,
cross-references that resolve, every answer with a $ or % figure checked)."""
import importlib.util
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
LEVELS = {"BASIC", "INTERMEDIATE", "ADVANCED"}
_checked = set()
_fail = []


def load(n):
    p = ROOT / "questions" / f"ch{n:02d}.py"
    spec = importlib.util.spec_from_file_location(f"ch{n:02d}", p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def text(q):
    parts = [q["q"], q["a"]] + [f"{a} {b}" for a, b in q.get("walk", [])] + [q.get(k) or "" for k in ("fu", "trap", "note")]
    return " ".join(parts)


def _norm(s):
    return s.replace("−", "-")


def has(mod, qid, *tokens):
    """every token (e.g. '$7.50', '25%') must appear in question qid as a whole token"""
    q = next((x for x in mod.Q if x["id"] == qid), None)
    if q is None:
        _fail.append(f"{qid}: not found"); return
    s = _norm(text(q))
    for tok in tokens:
        pat = r"(?<![\d.,])" + re.escape(_norm(tok)) + r"(?![\d])"
        if not re.search(pat, s):
            _fail.append(f"{qid}: '{tok}' not in the printed answer")
    _checked.add(qid)


def close(a, b, tol=1e-9):
    return abs(a - b) <= tol


def balanced(d_assets, d_liab, d_equity):
    if not close(d_assets, d_liab + d_equity, 1e-9):
        _fail.append(f"balance sheet does not balance: assets {d_assets} vs L {d_liab} + E {d_equity}")


def all_ids():
    ids = set()
    for p in sorted((ROOT / "questions").glob("ch*.py")):
        ids |= {q["id"] for q in load(int(p.stem[2:])).Q}
    return ids


def done(mod, chapter, no_math=(), pending=()):
    """pending: forward references to questions promised for a later batch (e.g. 5.32 from the free sample)"""
    Q = mod.Q
    ids = [q["id"] for q in Q]
    exp = [f"{chapter}.{i}" for i in range(1, len(Q) + 1)]
    if ids != exp:
        _fail.append(f"ids not sequential: {[i for i, e in zip(ids, exp) if i != e][:5]}")
    known = all_ids()
    for q in Q:
        s = text(q)
        if q["lvl"] not in LEVELS: _fail.append(f"{q['id']}: bad level {q['lvl']}")
        if "—" in s or "–" in s: _fail.append(f"{q['id']}: em or en dash")
        if re.search(r"\b(as a banker|when I was a banker|former banker|our bankers|I worked at)\b", s, re.I):
            _fail.append(f"{q['id']}: banker claim")
        if re.search(r"(\$\d|\d%)", s) and q["id"] not in _checked and q["id"] not in no_math:
            _fail.append(f"{q['id']}: has figures but no check")
        for ref in re.findall(r"\bSee (\d+\.\d+)", s):
            if int(ref.split(".")[0]) <= chapter and ref not in known and ref not in pending:
                _fail.append(f"{q['id']}: cross-reference {ref} does not exist")
        if not q["q"].rstrip().endswith(("?", ".")): _fail.append(f"{q['id']}: question has no end mark")
    if _fail:
        print("\n".join(_fail)); print(f"CHAPTER {chapter}: FAIL ({len(_fail)})"); raise SystemExit(1)
    print(f"CHAPTER {chapter}: ALL OK, {len(Q)} questions, {len(_checked)} with figures checked")
