"""report/rapor.md dosyasından teslime hazır Word raporu (report/rapor.docx) üretir.

Ne yapar?
  1. Markdown'ı Word'e uygun hale getirir: kapak sayfası, içindekiler, akış şeması resmi, sayfa sonları.
  2. pandoc ile .docx'e çevirir (başlık stilleri, tablolar, şekiller).
  3. Biçimi düzenler: Times New Roman 12, 1,5 satır aralığı, kenarlıklı tablolar, ortalanmış şekiller,
     sayfa numarası (kapakta görünmez).
  4. LibreOffice ile PDF'e çevirip her başlığın sayfasını bulur ve içindekiler tablosuna sayfa numaralarını yazar.
     (İçindekiler Word'de gerçek bir alan olarak durur: Word'de sağ tık > "Alanı Güncelleştir" ile yenilenebilir.)

Gerekenler: pandoc, python-docx, LibreOffice (soffice), pdftotext.
Kullanım:  python scripts/make_docx.py            # report/rapor.docx
           python scripts/make_docx.py --pdf      # ayrıca report/rapor.pdf
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from xml.sax.saxutils import escape

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "report"
FONT = "Times New Roman"

COVER_LINES = [  # (metin, punto, kalın, öncesinde boşluk pt)
    ("T.C.", 14, True, 0),
    ("DOKUZ EYLÜL ÜNİVERSİTESİ", 14, True, 0),
    ("İKTİSADİ VE İDARİ BİLİMLER FAKÜLTESİ", 14, True, 0),
    ("YÖNETİM BİLİŞİM SİSTEMLERİ BÖLÜMÜ", 14, True, 0),
    ("DÖNEM PROJESİ", 14, True, 60),
    ("YBS 4015: YAPAY ZEKA", 14, True, 12),
]


# ---------------------------------------------------------------- 1) Markdown ön işleme
def parse_cover(md: str) -> dict:
    """Kapaktaki başlık, alt başlık, üyeler, öğretim üyesi ve tarih bilgisini rapor.md'den okur."""
    cover = md[: md.index("</div>")]
    title = re.search(r"^# (.+)$", cover, re.M).group(1).strip()
    m = re.search(r"^\*([^*].*[^*])\*$", cover, re.M)
    subtitle = m.group(1).strip() if m else ""
    lines = [l.replace("<br>", "").strip() for l in cover.splitlines()]
    # üye listesi: başlıktan sonra, "Öğretim Üyesi"nden önceki ilk dolu paragraf
    t = next(k for k, l in enumerate(lines) if l.startswith("# "))
    j = lines.index("**Öğretim Üyesi**")
    block = [l for l in lines[t + 1:j]]
    members = []
    for l in block:
        if l and not l.startswith("*") and l != "":
            members.append(l)
        elif members and not l:
            break
    j = lines.index("**Öğretim Üyesi**")
    instructor = lines[j + 1]
    date = next(l for l in lines if l.startswith("İZMİR"))
    return {"title": title, "subtitle": subtitle, "members": members, "instructor": instructor, "date": date}


def prepare_markdown(md: str) -> tuple[str, list[str]]:
    """Kapak ve içindekileri çıkarır, Word'e uygun olmayan parçaları değiştirir. (metin, başlık listesi) döner."""
    md = md[md.index("</div>") + len("</div>"):]
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    # İçindekiler listesi yerine Word içindekiler alanı (yer tutucu, sonra doldurulur)
    md = re.sub(r"## İçindekiler\n.*?\n---\n", "TOC_PLACEHOLDER\n\n", md, flags=re.S)
    # Mermaid akış şeması yerine resim
    md = re.sub(r"```mermaid\n.*?```",
                "![](figures/m3_akis.png)\n\n*Şekil: M3 çok ajanlı akış (LangGraph). Doğrulama sonucuna göre taslak kabul "
                "edilir, bir tur daha araştırılır ya da düzeltilir.*", md, flags=re.S)
    # pandoc'ta liste öncesinde boş satır gerekir (GitHub'da gerekmez)
    md = re.sub(r"^((?!- |\* |\d+\. |\s|\||>).+)\n(?=(- |\* |1\. ))", r"\1\n\n", md, flags=re.M)
    # Yatay çizgiler: ana bölümler zaten yeni sayfada başlar
    md = re.sub(r"^---\s*$", "", md, flags=re.M)
    # Ek bölümleri tek başlık seviyesine
    heads = [(len(m.group(1)), m.group(2).strip()) for m in re.finditer(r"^(##|###) (.+)$", md, re.M)]
    return md, heads


# ---------------------------------------------------------------- 2) pandoc
def run_pandoc(md: str, out: Path, ref: Path) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".md", dir=REPORT, delete=False, encoding="utf-8") as f:
        f.write(md)
        tmp = Path(f.name)
    try:
        subprocess.run(["pandoc", str(tmp), "-f", "markdown-implicit_figures+pipe_tables", "-t", "docx",
                        "--shift-heading-level-by=-1", "--resource-path", str(REPORT),
                        "--reference-doc", str(ref), "-o", str(out)], check=True)
    finally:
        tmp.unlink()


def make_reference(path: Path) -> None:
    """pandoc'un varsayılan şablonundan stilleri ayarlanmış bir şablon üretir."""
    subprocess.run(["pandoc", "-o", str(path), "--print-default-data-file", "reference.docx"], check=True)
    doc = Document(str(path))
    st = {s.name: s for s in doc.styles}  # pandoc'ta ad "Heading 1"; python-docx'in st["Heading 1"] araması bunu bulamıyor

    def font(style, size, bold=None, italic=None, color=None, name=FONT):
        r = style.font
        r.name = name
        r.size = Pt(size)
        rpr = style.element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts"); rpr.append(rfonts)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rfonts.set(qn(a), name)
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
            if rfonts.get(qn(a)) is not None:
                del rfonts.attrib[qn(a)]
        if bold is not None: r.bold = bold
        if italic is not None: r.italic = italic
        r.color.rgb = RGBColor(*color) if color else RGBColor(0, 0, 0)

    for name in ("Normal", "Body Text", "First Paragraph", "Compact"):
        if name in st:
            font(st[name], 12)
            pf = st[name].paragraph_format
            pf.line_spacing = 1.5 if name != "Compact" else 1.15
            pf.space_after = Pt(6)
            pf.space_before = Pt(0)
            if name != "Compact":
                pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for name, size, before, after in (("Heading 1", 14, 0, 12), ("Heading 2", 12, 12, 6), ("Heading 3", 12, 10, 4)):
        font(st[name], size, bold=True)
        pf = st[name].paragraph_format
        pf.space_before = Pt(before); pf.space_after = Pt(after); pf.keep_with_next = True
        pf.line_spacing = 1.15
    st["Heading 1"].paragraph_format.space_before = Pt(18)
    st["Heading 3"].font.italic = True
    for name in ("Title", "Subtitle"):
        font(st[name], 16, bold=True)
    if "Source Code" in st:
        font(st["Source Code"], 8.5, name="Consolas")
    for name in ("Verbatim Char",):
        if name in st:
            # metin içindeki kod parçaları da Times New Roman (biçim kuralı: tek yazı tipi)
            font(st[name], 12)
    if "Hyperlink" in st:
        st["Hyperlink"].font.color.rgb = RGBColor(0x1F, 0x4E, 0x99)
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.left_margin = sec.right_margin = Cm(2.5)
    sec.top_margin = sec.bottom_margin = Cm(2.5)
    doc.save(str(path))


# ---------------------------------------------------------------- 3) biçim düzenleme
def set_cell_borders(table) -> None:
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "4"); el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "808080")
        borders.append(el)
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    tblPr.append(borders)


def fit_columns(table, total_twips: int) -> None:
    """Sütun genişliklerini içerik uzunluğuna göre paylaştırır ve tabloyu sayfa genişliğine yayar."""
    ncol = len(table.columns)
    lens = [0.0] * ncol
    for row in table.rows:
        for i, c in enumerate(row.cells[:ncol]):
            lens[i] = max(lens[i], min(len(c.text), 70))
    head = [max((len(w) for w in c.text.split()), default=0) for c in table.rows[0].cells[:ncol]]
    lens = [max(l, h * 1.3, 7) ** 0.8 for l, h in zip(lens, head)]
    widths = [int(total_twips * l / sum(lens)) for l in lens]
    tblPr = table._tbl.tblPr
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW"); tblPr.append(tblW)
    tblW.set(qn("w:w"), str(total_twips)); tblW.set(qn("w:type"), "dxa")
    lay = tblPr.find(qn("w:tblLayout"))
    if lay is None:
        lay = OxmlElement("w:tblLayout"); tblPr.append(lay)
    lay.set(qn("w:type"), "fixed")
    grid = table._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(w))
    for row in table.rows:
        for c, w in zip(row.cells, widths):
            tcPr = c._tc.get_or_add_tcPr()
            tcW = tcPr.find(qn("w:tcW"))
            if tcW is None:
                tcW = OxmlElement("w:tcW"); tcPr.insert(0, tcW)
            tcW.set(qn("w:w"), str(w)); tcW.set(qn("w:type"), "dxa")


def shade(cell, hex_color: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def add_page_number_footer(section) -> None:
    section.different_first_page_header_footer = True
    p = section.footer.paragraphs[0] if section.footer.paragraphs else section.footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for kind, text in (("begin", None), ("instr", " PAGE "), ("separate", None), ("text", "1"), ("end", None)):
        r = p.add_run()
        r.font.size = Pt(10); r.font.name = FONT
        if kind == "instr":
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = text; r._r.append(it)
        elif kind == "text":
            r.text = text
        else:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), kind); r._r.append(fc)


def add_run(p, text, size, bold=False, italic=False):
    r = p.add_run(text)
    r.font.name = FONT; r.font.size = Pt(size); r.bold = bold; r.italic = italic
    r._r.get_or_add_rPr().get_or_add_rFonts().set(qn("w:hAnsi"), FONT)
    return r


def build_cover(doc, info) -> None:
    """Belgenin en başına kapak sayfasını ekler."""
    body = doc.element.body
    first = body[0]
    paras = []

    def para(text, size, bold=False, italic=False, before=0, after=0):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = p.paragraph_format
        pf.space_before = Pt(before); pf.space_after = Pt(after); pf.line_spacing = 1.15
        if text:
            add_run(p, text, size, bold, italic)
        paras.append(p)
        return p

    for text, size, bold, before in COVER_LINES:
        para(text, size, bold, before=before)
    para(info["title"], 18, True, before=60, after=8)
    if info["subtitle"]:
        para(info["subtitle"], 12, italic=True, after=0)
    for k, m in enumerate(info["members"]):
        para(m, 12, before=60 if k == 0 else 2)
    para("Öğretim Üyesi", 12, True, before=60)
    para(info["instructor"], 12, before=2)
    last = para(info["date"], 12, True, before=80)
    br = OxmlElement("w:r"); b = OxmlElement("w:br"); b.set(qn("w:type"), "page"); br.append(b)
    last._p.append(br)
    for p in paras:
        first.addprevious(p._p)


TOC_STYLE_INDENT = {1: 0, 2: 0.6}


def toc_xml(heads, pages) -> str:
    """Önceden hesaplanmış sayfa numaralarıyla bir Word içindekiler alanı üretir."""
    out = ['<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
           '<w:pPr><w:pStyle w:val="Heading1"/><w:pageBreakBefore w:val="0"/></w:pPr><w:r><w:rPr><w:b/><w:sz w:val="28"/></w:rPr><w:t>İçindekiler</w:t></w:r></w:p>']
    n = len(heads)
    for k, ((lvl, text), page) in enumerate(zip(heads, pages)):
        ind = int(TOC_STYLE_INDENT.get(lvl - 1, 0) * 567)
        bold = '<w:b/>' if lvl == 2 else ''
        fld_begin = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText></w:r>'
                     '<w:r><w:fldChar w:fldCharType="separate"/></w:r>') if k == 0 else ''
        fld_end = '<w:r><w:fldChar w:fldCharType="end"/></w:r>' if k == n - 1 else ''
        out.append(
            '<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:pPr>'
            f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9060"/></w:tabs><w:spacing w:before="{60 if lvl == 2 else 0}" w:after="20" w:line="276" w:lineRule="auto"/>'
            f'<w:ind w:left="{ind}"/><w:jc w:val="left"/></w:pPr>{fld_begin}'
            f'<w:r><w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}"/>{bold}<w:sz w:val="24"/></w:rPr><w:t xml:space="preserve">{escape(text)}</w:t></w:r>'
            f'<w:r><w:rPr><w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}"/>{bold}<w:sz w:val="24"/></w:rPr><w:tab/><w:t>{page}</w:t></w:r>{fld_end}</w:p>')
    return out


PPR_ORDER = ["pStyle", "keepNext", "keepLines", "pageBreakBefore", "framePr", "widowControl", "numPr",
             "suppressLineNumbers", "pBdr", "shd", "tabs", "suppressAutoHyphens", "kinsoku", "wordWrap",
             "overflowPunct", "topLinePunct", "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid",
             "spacing", "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection",
             "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr", "sectPr", "pPrChange"]

TBLPR_ORDER = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW",
               "jc", "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook",
               "tblCaption", "tblDescription"]


def fix_xml_order(doc) -> None:
    """Sonradan eklenen öğeleri Word şemasının beklediği sıraya koyar; sayfa kenar boşluğu özniteliklerini tamamlar."""
    W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    rank = {W + n: i for i, n in enumerate(PPR_ORDER)}
    for pPr in doc.element.body.iter(W + "pPr"):
        kids = list(pPr)
        for k in kids:
            pPr.remove(k)
        for k in sorted(kids, key=lambda e: rank.get(e.tag, 99)):
            pPr.append(k)
    trank = {W + n: i for i, n in enumerate(TBLPR_ORDER)}
    for tblPr in doc.element.body.iter(W + "tblPr"):
        kids = list(tblPr)
        for k in kids:
            tblPr.remove(k)
        for k in sorted(kids, key=lambda e: trank.get(e.tag, 99)):
            tblPr.append(k)
    for pgMar in doc.element.body.iter(W + "pgMar"):
        for a, v in (("header", "708"), ("footer", "708"), ("gutter", "0")):
            if pgMar.get(W + a) is None:
                pgMar.set(W + a, v)


def postprocess(path: Path, info, heads, pages) -> None:
    from lxml import etree
    doc = Document(str(path))
    text_width = doc.sections[0].page_width - doc.sections[0].left_margin - doc.sections[0].right_margin
    # tablolar
    tw = int(text_width / 635)  # EMU -> twip
    for t in doc.tables:
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_cell_borders(t)
        fit_columns(t, tw)
        # başlık satırı her sayfada tekrar etsin, satırlar bölünmesin, küçük tablolar tek parça kalsın
        for ri, row in enumerate(t.rows):
            trPr = row._tr.get_or_add_trPr()
            cs = OxmlElement("w:cantSplit"); trPr.append(cs)
            if ri == 0:
                th = OxmlElement("w:tblHeader"); trPr.append(th)
            if len(t.rows) <= 15 and ri < len(t.rows) - 1:
                for c in row.cells:
                    for cp in c.paragraphs:
                        cp.paragraph_format.keep_with_next = True
        for ri, row in enumerate(t.rows):
            for c in row.cells:
                if ri == 0:
                    shade(c, "D9E2F3")
                for p in c.paragraphs:
                    p.paragraph_format.space_after = Pt(1)
                    p.paragraph_format.space_before = Pt(1)
                    p.paragraph_format.line_spacing = 1.0
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    for r in p.runs:
                        r.font.size = Pt(10)
                        if ri == 0:
                            r.bold = True
    # tablodan sonraki paragrafa boşluk
    for t in doc.tables:
        nxt = t._tbl.getnext()
        if nxt is not None and nxt.tag == qn("w:p"):
            pPr = nxt.find(qn("w:pPr"))
            if pPr is None:
                pPr = OxmlElement("w:pPr"); nxt.insert(0, pPr)
            sp = pPr.find(qn("w:spacing"))
            if sp is None:
                sp = OxmlElement("w:spacing"); pPr.append(sp)
            sp.set(qn("w:before"), "160")
    # resimler ve şekil altyazıları
    for shape in doc.inline_shapes:
        if shape.width > text_width:
            ratio = text_width / shape.width
            shape.width = int(shape.width * ratio); shape.height = int(shape.height * ratio)
    for p in doc.paragraphs:
        if p._p.findall(".//" + qn("w:drawing")):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(6)
        txt = p.text.strip()
        if re.match(r"Şekil( \d+)?:", txt) and all(r.italic for r in p.runs if r.text.strip()):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in p.runs:
                r.font.size = Pt(11); r.italic = False
            p.paragraph_format.space_after = Pt(12)
        if re.match(r"Tablo \d+\.", txt):
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(4)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for r in p.runs:
                r.font.size = Pt(11)
        if txt.startswith("n = 100 TruthfulQA") or txt.startswith("Pozitif sınıf"):
            p.paragraph_format.keep_with_next = txt.startswith("n = 100")
            for r in p.runs:
                r.font.size = Pt(11)
        if txt == "TOC_PLACEHOLDER":
            anchor = p._p
            for xml in toc_xml(heads, pages):
                anchor.addprevious(etree.fromstring(xml))
            anchor.getparent().remove(anchor)
    # Özet ve Kaynakça yeni sayfada; kaynakça maddeleri 10 punto, tek satır aralığı
    in_refs = False
    for p in doc.paragraphs:
        if p.style.name == "Heading 1" and p.text.strip() in ("Özet", "Kaynakça"):
            p.paragraph_format.page_break_before = True
            in_refs = p.text.strip() == "Kaynakça"
            continue
        if in_refs and p.style.name != "Heading 1":
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.space_after = Pt(6)
            for r in p.runs:
                r.font.size = Pt(12)
    # kod blokları (istemler): gri zemin
    for p in doc.paragraphs:
        if p.style.name == "Source Code":
            pPr = p._p.get_or_add_pPr()
            shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), "F2F2F2")
            pPr.append(shd)
            p.paragraph_format.line_spacing = 1.0
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    build_cover(doc, info)
    add_page_number_footer(doc.sections[0])
    fix_xml_order(doc)
    doc.core_properties.title = info["title"]
    doc.core_properties.author = ", ".join(re.sub(r"^\d+\s*–\s*", "", m) for m in info["members"])
    doc.save(str(path))


# ---------------------------------------------------------------- 4) sayfa numaraları
def to_pdf(docx: Path, outdir: Path) -> Path:
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(outdir), str(docx)],
                   check=True, capture_output=True)
    return outdir / (docx.stem + ".pdf")


def find_pages(pdf: Path, heads) -> list[int]:
    txt = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=True, capture_output=True, text=True).stdout
    pages = [re.sub(r"\s+", " ", p) for p in txt.split("\f")]
    res, start = [], 2  # kapak (1) ve içindekiler sonrası
    toc_end = 0
    for k, p in enumerate(pages):
        if "İçindekiler" in p:
            toc_end = k
    start = toc_end + 1
    for _, h in heads:
        key = re.sub(r"\s+", " ", h)[:40]
        page = next((k + 1 for k in range(start, len(pages)) if key in pages[k]), None)
        if page is None:
            page = res[-1] if res else start + 1
        res.append(page)
        start = page - 1
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", action="store_true", help="report/rapor.pdf de üret")
    a = ap.parse_args()
    md = (REPORT / "rapor.md").read_text(encoding="utf-8")
    info = parse_cover(md)
    body, heads = prepare_markdown(md)
    out = REPORT / "rapor.docx"
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        ref = td / "ref.docx"
        make_reference(ref)
        run_pandoc(body, out, ref)
        shutil.copy(out, td / "raw.docx")
        postprocess(out, info, heads, ["0"] * len(heads))          # 1. geçiş: sayfa numaraları bilinmiyor
        pages = find_pages(to_pdf(out, td), heads)
        shutil.copy(td / "raw.docx", out)
        postprocess(out, info, heads, [str(p) for p in pages])     # 2. geçiş: gerçek sayfa numaraları
        if a.pdf:
            shutil.copy(to_pdf(out, td), REPORT / "rapor.pdf")
    print(f"Yazıldı: {out}" + (" ve report/rapor.pdf" if a.pdf else ""))


if __name__ == "__main__":
    main()
