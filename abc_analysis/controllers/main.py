# -*- coding: utf-8 -*-
import io
from odoo import http
from odoo.http import request

# `content_disposition` location varies across Odoo versions:
#   - Odoo 17/18: odoo.http
#   - Odoo 16:    odoo.tools.misc
#   - Fallback:   build header manually
try:
    from odoo.http import content_disposition
except ImportError:
    try:
        from odoo.tools.misc import content_disposition
    except ImportError:
        from urllib.parse import quote
        def content_disposition(filename):
            return "attachment; filename*=UTF-8''%s" % quote(filename.encode('utf8'))

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False

# ── ARGB palette ──────────────────────────────────────────────────────────────
_DARK_BLUE  = "FF1F4E79"
_YELLOW     = "FFFFFF00"
_LT_YELLOW  = "FFFFF2CC"
_GREEN_H    = "FF92D050"   # Category-1 (revenue) header
_AMBER_H    = "FFFFC000"   # Category-2 (margin/profit) header
_ORANGE_H   = "FFFF9900"   # Category-3 (quantity) header
_LT_GREEN   = "FFD9EAD3"
_LT_AMBER   = "FFFCE5CD"
_LT_BLUE    = "FFD0E4F7"
_GREY       = "FFD9D9D9"
_WHITE      = "FFFFFFFF"
_CLASS_FILL = {"A": "FF00B050", "B": "FFFFC000", "C": "FFFF0000"}


def _fill(hex_color):
    return PatternFill(fill_type="solid", fgColor=hex_color)


def _border():
    s = Side(style="thin")
    return Border(left=s, right=s, top=s, bottom=s)


def _align(h="center", wrap=True):
    return Alignment(horizontal=h, vertical="center", wrap_text=wrap)


def _font(bold=False, size=10, color="FF000000"):
    return Font(bold=bold, size=size, color=color)


def _hcell(ws, ref, value, fill_color, bold=True, font_color="FF000000", size=10):
    c = ws[ref]
    c.value = value
    c.fill = _fill(fill_color)
    c.font = Font(bold=bold, size=size, color=font_color)
    c.alignment = _align()
    c.border = _border()
    return c


# ── Controller ────────────────────────────────────────────────────────────────

class AbcAnalysisExport(http.Controller):

    @http.route("/abc_analysis/export/<int:analysis_id>", type="http", auth="user")
    def export_excel(self, analysis_id, **kwargs):
        if not HAS_OPENPYXL:
            return request.make_response(
                "openpyxl is not installed on this server.",
                headers=[("Content-Type", "text/plain; charset=utf-8")],
            )

        analysis = request.env["abc.analysis"].browse(analysis_id)
        if not analysis.exists():
            return request.not_found()

        wb = openpyxl.Workbook()
        _build_main_sheet(wb.active, analysis)
        _build_summary_sheet(wb.create_sheet("Умумий"), analysis)

        buf = io.BytesIO()
        wb.save(buf)
        buf.seek(0)

        safe = analysis.name.replace("/", "-").replace("\\", "-")
        return request.make_response(
            buf.read(),
            headers=[
                (
                    "Content-Type",
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                ),
                ("Content-Disposition", content_disposition(f"ABC_{safe}.xlsx")),
            ],
        )


# ── Main sheet builder ────────────────────────────────────────────────────────

def _build_main_sheet(ws, analysis):
    ws.title = "ABC"

    # ── Row 1: title ─────────────────────────────────────────────────────────
    ws.merge_cells("A1:V1")
    c = ws["A1"]
    c.value = (
        f"{analysis.name}  |  {analysis.date_from} – {analysis.date_to}"
        f"  |  {analysis.company_id.name}"
    )
    c.fill   = _fill(_DARK_BLUE)
    c.font   = Font(bold=True, size=13, color=_WHITE)
    c.alignment = _align()
    ws.row_dimensions[1].height = 22

    # ── Row 2: column headers — order matches Google Sheets exactly ──────────
    HEADERS = [
        # (col_letter, label,                  fill,        width)
        ("A", "Бренд",                _GREY,       14),
        ("B", "Категория",            _GREY,       20),
        ("C", "Номенклатура+размер",  _GREY,       32),
        ("D", "Маҳсулот ранги",       _GREY,       12),
        ("E", "Сотилган сони",        _YELLOW,     12),
        ("F", "Таннарх",              _YELLOW,     14),
        ("G", "Савдо микдори",        _YELLOW,     14),
        ("H", "Ялпи Фойда",           _YELLOW,     14),
        ("I", "Маржа, %",             _YELLOW,     10),
        ("J", "Фойда микдори, %",     _LT_GREEN,   12),
        ("K", "Фойда йигилгани",      _LT_GREEN,   13),
        ("L", "1 Категория",          _GREEN_H,    14),
        ("M", "Маржа микдори, %",     _LT_AMBER,   12),
        ("N", "Маржа йигилгани",      _LT_AMBER,   13),
        ("O", "2 Категория",          _AMBER_H,    14),
        ("P", "Сон микдори, %",       _LT_BLUE,    12),
        ("Q", "Сон йигилгани",        _LT_BLUE,    13),
        ("R", "3 Категория",          _ORANGE_H,   14),
        ("S", "Умумий категория",     _GREY,       14),
        ("T", "Номланиши",            _GREY,       22),
        ("U", "Масъул бўлим",         _GREY,       18),
        ("V", "Аниқ тавсиялар",       _GREY,       50),
    ]

    for col_letter, label, fill_color, width in HEADERS:
        c = ws[f"{col_letter}2"]
        c.value = label
        c.fill  = _fill(fill_color)
        c.font  = _font(bold=True)
        c.alignment = _align()
        c.border = _border()
        ws.column_dimensions[col_letter].width = width

    ws.row_dimensions[2].height = 36

    lines = analysis.line_ids.sorted(lambda l: l.rank)

    # ── Data rows ─────────────────────────────────────────────────────────────
    num_fmt_float = '#,##0.00'
    num_fmt_pct   = '0.00'
    num_fmt_int   = '#,##0'

    # Cumulative columns (K/N/Q) use display-order values so all three
    # "йигилгани" columns read monotonically alongside the revenue-rank sort.
    # The per-dimension classes (L, O, R) still come from each dimension's own ranking.
    for row_i, line in enumerate(lines, start=3):
        row_vals = [
            ("A", line.brand or "",                                          None,          None),
            ("B", line.categ_id.complete_name or "",                         None,          "left"),
            ("C", line.product_id.display_name or "",                        None,          "left"),
            ("D", line.product_color or "",                                  None,          "left"),
            ("E", line.total_qty,                                            num_fmt_float, None),
            ("F", line.total_cost,                                           num_fmt_float, None),
            ("G", line.total_revenue,                                        num_fmt_float, None),
            ("H", line.gross_profit,                                         num_fmt_float, None),
            ("I", line.margin_pct,                                           num_fmt_pct,   None),
            ("J", line.revenue_pct,                                          num_fmt_pct,   None),
            ("K", line.cum_revenue_pct,                                      num_fmt_pct,   None),
            ("L", line.abc_class or "",                                      None,          None),
            ("M", line.margin_share_pct,                                     num_fmt_pct,   None),
            ("N", line.cum_margin_in_rev_pct,                                num_fmt_pct,   None),
            ("O", line.margin_abc_class or "",                               None,          None),
            ("P", line.qty_share_pct,                                        num_fmt_pct,   None),
            ("Q", line.cum_qty_in_rev_pct,                                   num_fmt_pct,   None),
            ("R", line.qty_abc_class or "",                                  None,          None),
            ("S", line.matrix_class or "",                                   None,          None),
            ("T", line.matrix_label or "",                                   None,          "left"),
            ("U", line.department or "",                                     None,          "left"),
            ("V", line.detailed_actions or line.recommendation or "",        None,          "left"),
        ]

        for col_letter, value, num_format, h_align in row_vals:
            c = ws[f"{col_letter}{row_i}"]
            c.value     = value
            c.border    = _border()
            c.alignment = _align(h=h_align or "center")
            if num_format:
                c.number_format = num_format

        # Colour ABC class cells (L, O, R)
        for col_letter, cls_value in [
            ("L", line.abc_class),
            ("O", line.margin_abc_class),
            ("R", line.qty_abc_class),
        ]:
            if cls_value in _CLASS_FILL:
                c = ws[f"{col_letter}{row_i}"]
                c.fill = _fill(_CLASS_FILL[cls_value])
                c.font = _font(bold=True, color=_WHITE if cls_value == "C" else "FF000000")

        # Colour the matrix cell (S) based on first letter of matrix_class
        mc = line.matrix_class or ""
        if mc and mc[0] in _CLASS_FILL:
            ws[f"S{row_i}"].fill = _fill(_CLASS_FILL[mc[0]])
            ws[f"S{row_i}"].font = _font(
                bold=True,
                color=_WHITE if mc[0] == "C" else "FF000000"
            )

    # ── Totals row ────────────────────────────────────────────────────────────
    total_row = len(lines) + 3
    ws[f"C{total_row}"] = "ЖАМИ"
    ws[f"C{total_row}"].font = _font(bold=True)
    ws[f"C{total_row}"].fill = _fill(_GREY)
    ws[f"C{total_row}"].border = _border()

    for col_letter, value in [
        ("E", analysis.total_qty),
        ("F", analysis.total_cost),
        ("G", analysis.total_revenue),
        ("H", analysis.total_profit),
    ]:
        c = ws[f"{col_letter}{total_row}"]
        c.value          = value
        c.number_format  = num_fmt_float
        c.font           = _font(bold=True)
        c.fill           = _fill(_GREY)
        c.border         = _border()
        c.alignment      = _align()

    ws.freeze_panes   = "E3"
    ws.auto_filter.ref = f"A2:V{len(lines) + 2}"


# ── Summary sheet builder ─────────────────────────────────────────────────────

def _build_summary_sheet(ws, analysis):
    ws.title = "Умумий"

    ws.merge_cells("A1:C1")
    c = ws["A1"]
    c.value     = "ABC Таҳлил — Умумий кўрсаткичлар"
    c.fill      = _fill(_DARK_BLUE)
    c.font      = Font(bold=True, size=12, color=_WHITE)
    c.alignment = _align()
    ws.row_dimensions[1].height = 22

    def _kv(row, label, value, val_fmt=None):
        lc = ws.cell(row=row, column=1, value=label)
        lc.font      = _font(bold=True)
        lc.fill      = _fill(_GREY)
        lc.border    = _border()
        lc.alignment = _align(h="left")

        vc = ws.cell(row=row, column=2, value=value)
        vc.border    = _border()
        vc.alignment = _align()
        if val_fmt:
            vc.number_format = val_fmt

    rows = [
        ("Давр",               f"{analysis.date_from} – {analysis.date_to}",    None),
        ("Корхона",            analysis.company_id.name,                          None),
        ("Умумий даромад",     analysis.total_revenue,                            "#,##0.00"),
        ("Умумий таннарх",     analysis.total_cost,                               "#,##0.00"),
        ("Умумий фойда",       analysis.total_profit,                             "#,##0.00"),
        ("Ўртача маржа, %",    analysis.avg_margin,                               "0.00"),
        ("Умумий сотилган",    analysis.total_qty,                                "#,##0.00"),
        ("Умумий буюртмалар",  analysis.total_orders,                             "#,##0"),
        ("Жами маҳсулотлар",   analysis.total_count,                              "#,##0"),
        ("Фаол маҳсулотлар",   analysis.active_count,                             "#,##0"),
        ("Ўлик захира (CCC)",  analysis.dead_count,                               "#,##0"),
        ("Парето конц. %",     analysis.pareto_product_pct,                       "0.00"),
        ("",                   "",                                                 None),
        ("— 1-Категория (Даромад) —", "",                                         None),
        ("А сони / даромади",  f"{analysis.count_a}  /  {analysis.revenue_a:.2f}", None),
        ("В сони / даромади",  f"{analysis.count_b}  /  {analysis.revenue_b:.2f}", None),
        ("С сони / даромади",  f"{analysis.count_c}  /  {analysis.revenue_c:.2f}", None),
        ("",                   "",                                                  None),
        ("— 2-Категория (Фойда) —", "",                                           None),
        ("А сони / фойдаси",   f"{analysis.count_margin_a}  /  {analysis.profit_a:.2f}", None),
        ("В сони / фойдаси",   f"{analysis.count_margin_b}  /  {analysis.profit_b:.2f}", None),
        ("С сони / фойдаси",   f"{analysis.count_margin_c}  /  {analysis.profit_c:.2f}", None),
        ("",                   "",                                                  None),
        ("— 3-Категория (Сон) —", "",                                             None),
        ("А сони / ҳажми",     f"{analysis.count_qty_a}  /  {analysis.qty_a:.2f}", None),
        ("В сони / ҳажми",     f"{analysis.count_qty_b}  /  {analysis.qty_b:.2f}", None),
        ("С сони / ҳажми",     f"{analysis.count_qty_c}  /  {analysis.qty_c:.2f}", None),
        ("",                   "",                                                  None),
        ("AAA (Юлдуз)",        analysis.count_aaa,                                "#,##0"),
        ("CCC (Ўлик захира)",  analysis.count_ccc,                                "#,##0"),
    ]

    for i, (label, value, fmt) in enumerate(rows, start=2):
        _kv(i, label, value, fmt)

    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 22
