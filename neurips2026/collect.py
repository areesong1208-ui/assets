"""NeurIPS 2026 채택 논문 수집 → xlsx.
인증 헤더(OpenReview 토큰, Anthropic 키)는 프록시가 주입한다고 가정. 직접 넣으려면 환경변수 사용.
실행: python3 collect.py [--model claude-sonnet-5-5] [--limit N]
재실행 시 progress.jsonl 기준으로 이어서 처리.
"""
import argparse, io, json, os, re, sys, time
import urllib.request, urllib.parse
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
from pypdf import PdfReader

VENUE = "NeurIPS.cc/2026/Conference"
API = "https://api2.openreview.net"
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
PROGRESS = os.path.join(OUT_DIR, "progress.jsonl")
XLSX = os.path.join(OUT_DIR, "neurips2026_accepted.xlsx")
COLS = ["제목", "저자", "교신저자", "소속", "DOI", "제목 한글", "70자 기존 1개",
        "기술 이름", "기술 설명 70자", "특징1", "특징2", "시사점"]


def http(url, data=None, headers=None, raw=False, tries=5):
    h = {"Content-Type": "application/json"} if data else {}
    h.update(headers or {})
    tok = os.environ.get("OPENREVIEW_TOKEN")
    if tok and "openreview" in url:
        h["Authorization"] = f"Bearer {tok}"
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers=h)
            with urllib.request.urlopen(req, timeout=120) as r:
                b = r.read()
                return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 529) and i < tries - 1:
                time.sleep(2 ** i * 3); continue
            raise RuntimeError(f"{e.code} {url}: {e.read()[:300]!r}")
        except Exception:
            if i < tries - 1: time.sleep(2 ** i * 3); continue
            raise


def fetch_notes():
    notes, off = [], 0
    while True:
        q = urllib.parse.urlencode({"content.venueid": VENUE, "limit": 1000, "offset": off})
        batch = http(f"{API}/notes?{q}")["notes"]
        notes += batch
        print(f"[목록] {len(notes)}편", flush=True)
        if len(batch) < 1000: return notes
        off += 1000


def v(c, k):
    x = c.get(k, {})
    return x.get("value") if isinstance(x, dict) else x


def profile_affils(ids):
    """OpenReview 프로필의 현재 소속(이력 최상단)."""
    out, ids = {}, [i for i in ids if i and i.startswith("~")]
    for s in range(0, len(ids), 50):
        q = urllib.parse.urlencode({"ids": ",".join(ids[s:s + 50])})
        try:
            for p in http(f"{API}/profiles?{q}").get("profiles", []):
                hist = p.get("content", {}).get("history") or []
                inst = (hist[0].get("institution") or {}).get("name") if hist else None
                if inst: out[p["id"]] = inst
        except Exception as e:
            print(f"  프로필 조회 실패: {e}", flush=True)
    return out


def pdf_first_page(note_id):
    try:
        b = http(f"https://openreview.net/pdf?id={note_id}", raw=True)
        return (PdfReader(io.BytesIO(b)).pages[0].extract_text() or "")[:6000]
    except Exception as e:
        return f"(PDF 추출 실패: {e})"


PROMPT = """다음 NeurIPS 2026 논문 정보로 JSON만 출력하라(설명·코드블록 금지).
키: 교신저자, 소속, 제목한글, 기존, 기술이름, 기술설명, 특징1, 특징2, 시사점
- 교신저자: 메타데이터에 있으면 그대로, 없으면 PDF 첫 페이지의 * / † / 'Corresponding author' / 이메일 표시로 판단. 판단 불가면 "확인불가".
- 소속: 메타데이터 소속이 비어 있으면 PDF 첫 페이지에서 추출, 기관명만 '; '로 구분(중복 제거).
- 제목한글: 제목의 자연스러운 한국어 번역.
- 기존: 이 논문이 해결하려는 기존 방법의 한계 1개, 70자 이내 한국어.
- 기술이름: 제안 기법/모델 이름(고유명 없으면 짧은 한국어 명칭).
- 기술설명: 70자 이내 한국어.
- 특징1, 특징2: 각 50자 이내 한국어 핵심 특징.
- 시사점: 80자 이내 한국어.

제목: {title}
저자: {authors}
메타데이터 소속: {affils}
초록: {abstract}
PDF 첫 페이지:
{page}"""


def llm(model, d):
    body = {"model": model, "max_tokens": 1200,
            "messages": [{"role": "user", "content": PROMPT.format(**d)}]}
    h = {"anthropic-version": "2023-06-01"}
    if os.environ.get("ANTHROPIC_API_KEY"): h["x-api-key"] = os.environ["ANTHROPIC_API_KEY"]
    r = http("https://api.anthropic.com/v1/messages", body, h)
    t = "".join(c.get("text", "") for c in r["content"])
    return json.loads(re.search(r"\{.*\}", t, re.S).group(0))


def write_xlsx(rows, path):
    wb = Workbook(); ws = wb.active; ws.title = "NeurIPS2026"
    ws.append(COLS)
    for c in ws[1]: c.font = Font(bold=True)
    for r in rows: ws.append([r.get(k, "") for k in COLS])
    widths = [50, 40, 18, 40, 22, 40, 40, 18, 40, 30, 30, 45]
    for i, w in enumerate(widths): ws.column_dimensions[chr(65 + i)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    tmp = path + ".tmp"; wb.save(tmp); os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="claude-sonnet-5-5")
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()

    notes = fetch_notes()
    if a.limit: notes = notes[:a.limit]
    total = len(notes)
    done = {}
    if os.path.exists(PROGRESS):
        for line in open(PROGRESS, encoding="utf-8"):
            r = json.loads(line); done[r["_id"]] = r
    print(f"[시작] 총 {total}편, 기처리 {len(done)}편", flush=True)

    for s in range(0, total, 100):
        chunk = [n for n in notes[s:s + 100] if n["id"] not in done]
        aff = profile_affils({i for n in chunk for i in (v(n["content"], "authorids") or [])})
        for n in chunk:
            c = n["content"]
            authors = v(c, "authors") or []
            aids = v(c, "authorids") or []
            affs = list(dict.fromkeys(aff[i] for i in aids if i in aff))
            corr_meta = v(c, "corresponding_author") or v(c, "corresponding_authors")
            need_pdf = not affs or len(affs) < len({i for i in aids}) * 0.5 or not corr_meta
            page = pdf_first_page(n["id"]) if need_pdf else "(생략)"
            d = {"title": v(c, "title"), "authors": ", ".join(authors),
                 "affils": "; ".join(affs) or "(없음)", "abstract": (v(c, "abstract") or "")[:3000], "page": page}
            try:
                g = llm(a.model, d)
            except Exception as e:
                print(f"  LLM 실패 {n['id']}: {e}", flush=True); g = {}
            row = {"_id": n["id"], "제목": d["title"], "저자": d["authors"],
                   "교신저자": corr_meta if isinstance(corr_meta, str) else (", ".join(corr_meta) if corr_meta else g.get("교신저자", "")),
                   "소속": "; ".join(affs) if affs and not need_pdf else g.get("소속", "; ".join(affs)),
                   "DOI": v(c, "doi") or "", "제목 한글": g.get("제목한글", ""), "70자 기존 1개": g.get("기존", ""),
                   "기술 이름": g.get("기술이름", ""), "기술 설명 70자": g.get("기술설명", ""),
                   "특징1": g.get("특징1", ""), "특징2": g.get("특징2", ""), "시사점": g.get("시사점", "")}
            done[n["id"]] = row
            with open(PROGRESS, "a", encoding="utf-8") as f: f.write(json.dumps(row, ensure_ascii=False) + "\n")
        rows = [done[n["id"]] for n in notes if n["id"] in done]
        write_xlsx(rows, XLSX)
        print(f"[중간저장] {len(rows)}/{total} ({len(rows) * 100 // total}%) → {XLSX}", flush=True)
    print("[완료]", flush=True)


if __name__ == "__main__":
    main()
