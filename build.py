"""Build index.html for the free BIR Toolkit page (technext.asia look, "follow one sale" layout).

Run: python build.py   (writes index.html next to this file)
ITEMS holds the 14 tools; FILES the downloads; PREVIEWS the real "look inside" images
(made by _src/previews/make_previews.py); covers live in assets/img/cover/NN.webp.
"""
import html, json, pathlib, subprocess, warnings
warnings.filterwarnings("ignore")

BOOK = "https://technext.odoo.com/appointment/2?utm_source=bir-toolkit&utm_medium=toolkit-page&utm_content="
SITE = "https://technext.asia/"
ROOT = pathlib.Path(__file__).parent
FACTS_AS_OF = "17 December 2026"

ROLES = [("owner", "Owners"), ("accountant", "Accountants"), ("finance", "Finance teams"),
         ("seller", "Online sellers"), ("firm", "Accounting firms")]

# where in the life of one sale each group helps (library order)
GROUPS = [
    ("invoice", "Before and at the invoice", "Know if e-invoicing covers you, pick a provider and fix customer records before they reach an invoice."),
    ("books", "In the books", "What a clean set of books and BIR reports looks like, and the words you will meet on the way."),
    ("close", "At month-end", "Close and lock each month so the numbers behind every report stop moving."),
    ("quarter", "At the quarter: 2307, SAWT and payouts", "Tie the tax your customers withheld to your SAWT, and your marketplace payouts to your sales."),
    ("firm", "For accounting firms", "Ready-made material to brief your clients, with your firm as their first call."),
]

# no, slug, title, line, group, roles, kind (Guide|Workbook|Online tool|Video|Kit)
ITEMS = [
    ("02", "coverage-self-check", "Coverage Self-Check",
     "Four questions, about a minute. You get Likely covered, Likely exempt or Not sure, then confirm with your RDO.",
     "invoice", ["owner", "seller"], "Online tool"),
    ("01", "field-guide", "BIR E-Invoicing Field Guide",
     "Who is likely covered, four myths, 8 checks on your system and 7 questions to ask any provider.",
     "invoice", ["owner", "seller", "finance"], "Guide"),
    ("04", "master-data-clean-up", "Customer Master Data Clean-up",
     "Flags missing or badly formatted TINs, missing branch codes, thin addresses and duplicates across up to 500 customers.",
     "invoice", ["finance", "accountant"], "Workbook"),
    ("15", "withholding-line-checklist", "Withholding Line on Invoices Checklist",
     "Since RR 6-2026, withholding shows as its own line on the invoice. A sample invoice and five checks before your next one.",
     "invoice", ["owner", "accountant", "finance", "firm"], "Guide"),
    ("03", "readiness-and-provider-workbook", "E-Invoicing Readiness and Provider Workbook",
     "Track the 8 checks as a team, ask every provider the same 7 questions and score up to three quotes side by side.",
     "invoice", ["owner", "finance"], "Workbook"),
    ("11", "e-invoicing-in-3-minutes", "E-invoicing in 3 minutes",
     "Three short videos: what changes, who is covered and what to check first.",
     "invoice", ["owner"], "Video"),
    ("05", "cas-sample-reports", "BIR CAS Sample Reports Pack",
     "Annotated sample journals, ledger, 2307 data, SLSP and SAWT, with what to check on every page.",
     "books", ["accountant", "firm"], "Guide"),
    ("17", "books-registration-guide", "Books of Accounts Registration Guide",
     "Manual, loose-leaf or computerized books: what to register through ORUS, and when, with a checklist.",
     "books", ["owner", "accountant", "firm"], "Guide"),
    ("12", "walkthrough-one-sale", "Walkthrough: one sale to BIR outputs",
     "One sale followed from the invoice to the books, the 2307, the SAWT and the SLSP.",
     "books", ["finance", "accountant"], "Video"),
    ("10", "bir-terms", "BIR Terms in Plain English",
     "40 terms, from 2306 to TIN, each in one or two plain sentences. Searchable online.",
     "books", ["accountant", "firm", "owner"], "Guide"),
    ("07", "month-end-close", "Month-End Close Checklist",
     "Ten close steps in order, from bank reconciliation to locking the period, with a year view and a close log.",
     "close", ["accountant", "finance"], "Workbook"),
    ("06", "2307-sawt-tie-out", "2307 vs SAWT Tie-out",
     "Match the 2307s you received against your SAWT, per customer and quarter, and list the missing certificates.",
     "quarter", ["accountant", "firm", "finance"], "Workbook"),
    ("16", "2307-certificate-tracker", "2307 Certificate Tracker",
     "Log every 2307 you expect, see what is still missing and for how long, with quarter totals ready for the tie-out.",
     "quarter", ["accountant", "finance", "firm"], "Workbook"),
    ("08", "marketplace-payout-recon", "Marketplace Payout Recon",
     "Reconcile each platform's payouts against gross sales, fees, vouchers and bank deposits, month by month.",
     "quarter", ["seller"], "Workbook"),
    ("18", "online-sellers-cta-ruling", "Online Sellers After the CTA Ruling",
     "The court voided the marketplace withholding rules, but the ruling is not final. What to keep and what to ask your accountant.",
     "quarter", ["seller", "owner"], "Guide"),
    ("14", "accounting-firm-client-kit", "Accounting Firm Client Kit",
     "A briefing PDF, a ready client email and the self-check link, for firms to send to their clients.",
     "firm", ["firm"], "Kit"),
]

# the three most useful, shown large first (demand audit 17 Dec 2026)
FEATURED = {
    "06": ["Paste the 2307s you received and your SAWT lines",
           "Each customer and quarter shows Matched, Amount differs, Missing certificate or Not in SAWT",
           "A chase list of the certificates still missing"],
    "05": ["Sales, purchase and general journals, and the general ledger",
           "2307 data, the SLSP sales side and the SAWT, each annotated",
           "A short What to check list on every page"],
    "02": ["Four yes or no questions",
           "Likely covered, Likely exempt or Not sure, with the reason",
           "Nothing is sent anywhere, and there is no form"],
}

F = "assets/files/"
FILES = {  # (label, path); first = main button
    "01": [("Download PDF", F + "01-technext-bir-e-invoicing-field-guide.pdf")],
    "02": [("Start the self-check", "tools/02-coverage-self-check.html")],
    "03": [("Download Excel", F + "03-technext-e-invoicing-readiness-and-provider-workbook.xlsx")],
    "04": [("Download Excel", F + "04-technext-customer-master-data-clean-up.xlsx")],
    "05": [("Download PDF", F + "05-technext-bir-cas-sample-reports.pdf")],
    "06": [("Download Excel", F + "06-technext-2307-sawt-tie-out.xlsx")],
    "07": [("Download PDF", F + "07-technext-month-end-close-checklist.pdf"), ("Excel version", F + "07-technext-month-end-close-checklist.xlsx")],
    "08": [("Download Excel", F + "08-technext-marketplace-payout-recon.xlsx")],
    "10": [("Open online", "tools/10-bir-terms.html"), ("PDF version", F + "10-technext-bir-terms.pdf")],
    "11": [("Watch 1: What changes", F + "11-technext-e-invoicing-in-3-minutes-1-what-changes.mp4"),
           ("2: Who is covered", F + "11-technext-e-invoicing-in-3-minutes-2-who-is-covered.mp4"),
           ("3: What to check first", F + "11-technext-e-invoicing-in-3-minutes-3-what-to-check-first.mp4")],
    "12": [("Watch the video", F + "12-technext-walkthrough-one-sale-to-bir-outputs.mp4")],
    "14": [("Download the kit (ZIP)", F + "14-technext-accounting-firm-client-kit.zip"), ("Briefing PDF", F + "14-technext-accounting-firm-client-briefing.pdf")],
    "15": [("Download PDF", F + "15-technext-withholding-line-on-invoices-checklist.pdf")],
    "16": [("Download Excel", F + "16-technext-2307-certificate-tracker.xlsx")],
    "17": [("Download PDF", F + "17-technext-books-of-accounts-registration-guide.pdf")],
    "18": [("Download PDF", F + "18-technext-online-sellers-after-the-cta-ruling.pdf")],
}

PV = "assets/img/pv/"
PREVIEWS = {  # real look-inside images: (path, caption)
    "01": [(PV + "01-p1.webp", "Cover"), (PV + "01-p5.webp", "8 checks on your system")],
    "02": [(PV + "02-tool.webp", "The first question")],
    "03": [(PV + "03-sheet.webp", "8 checks as a team tracker, sample data"), (PV + "03q-sheet.webp", "Three quotes compared, sample data")],
    "04": [(PV + "04-sheet.webp", "Customers sheet with its checks, sample data")],
    "05": [(PV + "05-p3.webp", "The sample invoice, with the withholding line"), (PV + "05-p4.webp", "Sales journal, annotated"), (PV + "05-p8.webp", "2307 data"), (PV + "05-p1.webp", "Cover")],
    "06": [(PV + "06-sheet.webp", "Tie-out sheet, recalculated with the sample data")],
    "07": [(PV + "07-p1.webp", "Checklist, page 1"), (PV + "07-xlsx-sheet.webp", "Close log in the Excel version")],
    "08": [(PV + "08-sheet.webp", "Recon sheet, sample data")],
    "10": [(PV + "10-tool.webp", "Online glossary"), (PV + "10-p1.webp", "PDF version")],
    "12": [(PV + "12-frame.webp", "A frame from the video")],
    "14": [(PV + "14-p1.webp", "Client briefing, with your firm's details"), (PV + "14-p3.webp", "Three checks and the RR 6-2026 note")],
    "15": [(PV + "15-p1.webp", "What changed on invoices"), (PV + "15-p2.webp", "The sample invoice with the new line")],
    "16": [(PV + "16-sheet.webp", "2307 log, sample data"), (PV + "16-summary.webp", "Quarter summary for the tie-out")],
    "17": [(PV + "17-p1.webp", "The three kinds of books"), (PV + "17-p3.webp", "ORUS in five steps")],
    "18": [(PV + "18-p1.webp", "What the court decided"), (PV + "18-p2.webp", "What to do now")],
}

# tools our BIR Compliance Expert has checked; until then the page carries one review note
REVIEWED = set()


def ic(paths, fill=False, sw=2):
    return (f'<svg class="ic" viewBox="0 0 24 24" fill="{"currentColor" if fill else "none"}" stroke="{"none" if fill else "currentColor"}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>')


ARROW = ic('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>')
DOWN = ic('<path d="M12 4v14"/><path d="m6 12 6 6 6-6"/>')
DL = ic('<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M5 21h14"/>')
PLAY = ic('<path d="M8 5v14l11-7z"/>', fill=True)
EYE = ic('<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>')
CAL = ic('<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>')
CHECK = ic('<path d="M20 6 9 17l-5-5"/>')
CLOSE = ic('<path d="M18 6 6 18M6 6l12 12"/>')
PREV = ic('<path d="m15 18-6-6 6-6"/>')
NEXT = ic('<path d="m9 18 6-6-6-6"/>')


def human(n):
    return f"{n / 1048576:.1f} MB" if n >= 1048576 else f"{max(1, round(n / 1024))} KB"


def meta(no):
    """Honest facts about the main file: pages, sheets, minutes, size."""
    files = FILES[no]
    p = ROOT / files[0][1]
    bits = []
    try:
        if p.suffix == ".pdf":
            import pymupdf
            bits.append(f"PDF · {len(pymupdf.open(p))} pages")
        elif p.suffix == ".xlsx":
            import openpyxl
            n = len(openpyxl.load_workbook(p, read_only=True).sheetnames)
            bits.append(f"Excel · {n} sheets")
        elif p.suffix == ".mp4":
            tot = 0.0
            for _, q in files:
                out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(ROOT / q)],
                                     capture_output=True, text=True).stdout.strip()
                tot += float(out or 0)
            mins = round(tot / 60)
            bits.append(f"Video · {len(files)} clips · {mins} min" if len(files) > 1 else f"Video · {mins} min")
        elif p.suffix == ".html":
            bits.append("Online · opens in your browser")
        elif p.suffix == ".zip":
            bits.append("ZIP · PDF + email")
    except Exception:
        pass
    if p.suffix in (".pdf", ".xlsx", ".zip"):
        bits.append(human(p.stat().st_size))
    if no == "07":
        bits[0] = bits[0].replace("PDF", "PDF + Excel")
    if no == "10":
        bits = ["Online + PDF · 40 terms"]
    return " · ".join(bits)


def link(no, slug, label, p, primary, where):
    e = html.escape
    page, vid = p.endswith(".html"), p.endswith(".mp4")
    attrs = ' target="_blank" rel="noopener"' if (page or vid) else ' download'
    icon = ARROW if page else (PLAY if vid else DL)
    cls = "btn btn-primary tk-get" if primary else "tk-alt"
    return f'<a class="{cls}" href="{p}"{attrs} data-item="{no}-{slug}" data-where="{where}">{e(label)} {icon}</a>'


def actions(it, where):
    no, slug = it[0], it[1]
    files = FILES[no]
    out = link(no, slug, files[0][0], files[0][1], True, where)
    alts = "".join(link(no, slug, l, p, False, where) for l, p in files[1:])
    if no in PREVIEWS:
        alts += f'<button type="button" class="tk-alt tk-peek" data-peek="{no}">{EYE}Look inside</button>'
    return out + (f'<span class="tk-alts">{alts}</span>' if alts else "")


def cover(no, cls, eager=False):
    lazy = "" if eager else 'loading="lazy" '
    return (f'<img class="{cls}" src="assets/img/cover/{no}.webp" alt="" width="1600" height="1000" '
            f'{lazy}decoding="async">')


def featured_html(items):
    e = html.escape
    out = []
    for i, no in enumerate(FEATURED):
        it = next(x for x in items if x[0] == no)
        pts = "".join(f"<li>{CHECK}<span>{e(t)}</span></li>" for t in FEATURED[no])
        out.append(f'''
      <article class="tk-feat{' tk-feat--wide' if i == 0 else ''}" id="tool-{no}">
        <div class="tk-feat-art">{cover(no, "tk-cov")}</div>
        <div class="tk-feat-body">
          <p class="tk-kind">{e(it[6])} · {e(meta(no))}</p>
          <h3>{e(it[2])}</h3>
          <p class="tk-line">{e(it[3])}</p>
          <ul class="tk-pts">{pts}</ul>
          <div class="tk-act">{actions(it, "featured")}</div>
        </div>
      </article>''')
    return "".join(out)


def row_html(it):
    e = html.escape
    no, slug, title, line, group, roles, kind = it
    checked = '<span class="tk-ok">' + CHECK + 'Expert-checked</span>' if no in REVIEWED else ""
    anchor = "" if no in FEATURED else f' id="tool-{no}"'
    return f'''
        <li class="tk-row" data-roles="{' '.join(roles)}"{anchor}>
          <div class="tk-row-art">{cover(no, "tk-thumb")}</div>
          <div class="tk-row-body">
            <p class="tk-kind">{e(kind)} · {e(meta(no))}{checked}</p>
            <h4>{e(title)}</h4>
            <p class="tk-line">{e(line)}</p>
            <div class="tk-act">{actions(it, "library")}</div>
          </div>
        </li>'''


def library_html(items):
    e = html.escape
    out = []
    for key, title, sub in GROUPS:
        rows = [it for it in items if it[4] == key]
        body = "".join(row_html(it) for it in rows)
        out.append(f'''
      <section class="tk-group" data-group="{key}" aria-labelledby="g-{key}">
        <header class="tk-group-head"><h3 id="g-{key}">{e(title)}</h3><p>{e(sub)}</p></header>
        <ul class="tk-rows">{body}
        </ul>
      </section>''')
    return "".join(out)


def build():
    e = html.escape
    items = ITEMS
    tabs = [f'<button type="button" class="tk-tab" aria-pressed="true" data-role="all">Everything <span>{len(items)}</span></button>']
    for k, label in ROLES:
        n = sum(1 for it in items if k in it[5])
        tabs.append(f'<button type="button" class="tk-tab" aria-pressed="false" data-role="{k}">{e(label)} <span>{n}</span></button>')
    peek = {no: [{"src": s, "cap": c} for s, c in v] for no, v in PREVIEWS.items()}
    titles = {it[0]: it[2] for it in items}
    review = ("" if len(REVIEWED) == len(items) else
              "Every tool is in its final check by our BIR Compliance Expert. Facts as of " + FACTS_AS_OF + ".")
    page = TEMPLATE
    for k, v in {
        "{{BOOK}}": BOOK, "{{SITE}}": SITE, "{{ARROW}}": ARROW, "{{DOWN}}": DOWN, "{{CAL}}": CAL, "{{CHECK}}": CHECK,
        "{{CLOSE}}": CLOSE, "{{PREV}}": PREV, "{{NEXT}}": NEXT, "{{PLAY}}": PLAY,
        "{{TABS}}": "\n        ".join(tabs), "{{FEATURED}}": featured_html(items), "{{LIBRARY}}": library_html(items),
        "{{FACTS}}": FACTS_AS_OF, "{{REVIEW}}": review, "{{COUNT}}": str(len(items)),
        "{{PEEK_JSON}}": json.dumps({"img": peek, "title": titles}),
    }.items():
        page = page.replace(k, v)
    assert "{{" not in page, page[page.find("{{"):page.find("{{") + 40]
    out = ROOT / "index.html"
    out.write_text(page, encoding="utf-8")
    missing = [p for v in FILES.values() for _, p in v if not (ROOT / p).exists()]
    missing += [p for v in PREVIEWS.values() for p, _ in v if not (ROOT / p).exists()]
    missing += [f"assets/img/cover/{it[0]}.webp" for it in items if not (ROOT / f"assets/img/cover/{it[0]}.webp").exists()]
    print("wrote", out, len(page), "bytes,", len(items), "items; missing:", missing or "none")


TEMPLATE = (ROOT / "template.html").read_text(encoding="utf-8")

if __name__ == "__main__":
    build()
