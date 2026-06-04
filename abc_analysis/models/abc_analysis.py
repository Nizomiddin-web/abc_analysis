# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import ValidationError
from datetime import date, timedelta

from .abc_matrix_data import get_matrix_info

THRESHOLD_MAX = 100.0


class AbcAnalysis(models.Model):
    _name = 'abc.analysis'
    _description = 'ABC Analysis'
    _order = 'create_date desc'

    name = fields.Char(
        string='Analysis Name',
        required=True,
        default=lambda self: f"ABC Analysis - {date.today().strftime('%d/%m/%Y')}"
    )
    date_from = fields.Date(
        string='Date From', required=True,
        default=lambda self: date.today().replace(day=1),
    )
    date_to = fields.Date(
        string='Date To', required=True,
        default=lambda self: date.today(),
    )
    categ_ids = fields.Many2many(
        'product.category',
        string='Product Categories',
        help='Leave empty to include all categories',
    )
    threshold_a = fields.Float(
        string='Class A Threshold (%)',
        default=80.0,
        help='Cumulative % for Class A (Pareto principle, usually 80%)',
    )
    threshold_b = fields.Float(
        string='Class B Threshold (%)',
        default=95.0,
        help='Cumulative % for Class B (A+B, usually 95%)',
    )
    # Derived threshold spreads (used in view labels to stay in sync with the thresholds)
    threshold_b_range = fields.Float(
        string='Class B Range (%)',
        compute='_compute_threshold_ranges', store=True, digits=(5, 1),
        help='Width of Class B — threshold_b minus threshold_a.',
    )
    threshold_c_range = fields.Float(
        string='Class C Range (%)',
        compute='_compute_threshold_ranges', store=True, digits=(5, 1),
        help='Width of Class C — 100 minus threshold_b.',
    )

    @api.depends('threshold_a', 'threshold_b')
    def _compute_threshold_ranges(self):
        for rec in self:
            rec.threshold_b_range = max(rec.threshold_b - rec.threshold_a, 0)
            rec.threshold_c_range = max(100.0 - rec.threshold_b, 0)
    line_ids = fields.One2many(
        'abc.analysis.line', 'analysis_id', string='Analysis Lines',
    )
    state = fields.Selection([
        ('draft', 'Draft'),
        ('done', 'Computed'),
    ], string='Status', default='draft')
    include_all_products = fields.Boolean(
        string='Include All Products',
        default=True,
        help='If checked, all sale_ok products are included even without sales.',
    )
    product_type = fields.Selection([
        ('all', 'All Products'),
        ('goods', 'Goods'),
        ('service', 'Services'),
        ('combo', 'Combos'),
    ], string='Product Type', default='all', required=True)

    # ─── Overall summary KPIs ─────────────────────────────────
    total_revenue = fields.Float(string='Total Revenue', compute='_compute_stats', store=True)
    total_cost = fields.Float(string='Total Cost', compute='_compute_stats', store=True)
    total_profit = fields.Float(string='Gross Profit', compute='_compute_stats', store=True)
    avg_margin = fields.Float(string='Average Margin %', compute='_compute_stats', store=True, digits=(5, 2))
    total_qty = fields.Float(string='Total Units Sold', compute='_compute_stats', store=True)
    total_orders = fields.Integer(string='Total Orders', compute='_compute_stats', store=True)

    total_count = fields.Integer(string='Total Products', compute='_compute_stats', store=True)
    active_count = fields.Integer(string='Active (Sold) Products', compute='_compute_stats', store=True)
    dead_count = fields.Integer(string='Dead Stock (No Sales)', compute='_compute_stats', store=True)

    pareto_product_pct = fields.Float(
        string='Pareto Concentration %',
        compute='_compute_stats', store=True, digits=(5, 2),
        help='% of products (Class A) that generate the first 80% of revenue. '
             'Lower = more concentrated.',
    )

    # Matrix-specific counts (smart buttons)
    count_aaa = fields.Integer(string='AAA (Star) Count', compute='_compute_stats', store=True)
    count_ccc = fields.Integer(string='CCC (Dead Stock) Count', compute='_compute_stats', store=True)

    # Category 1 — Revenue ABC
    count_a = fields.Integer(string='Revenue A Count', compute='_compute_stats', store=True)
    count_b = fields.Integer(string='Revenue B Count', compute='_compute_stats', store=True)
    count_c = fields.Integer(string='Revenue C Count', compute='_compute_stats', store=True)
    revenue_a = fields.Float(string='Revenue A', compute='_compute_stats', store=True)
    revenue_b = fields.Float(string='Revenue B', compute='_compute_stats', store=True)
    revenue_c = fields.Float(string='Revenue C', compute='_compute_stats', store=True)

    # Category 2 — Profit ABC
    count_margin_a = fields.Integer(string='Profit A Count', compute='_compute_stats', store=True)
    count_margin_b = fields.Integer(string='Profit B Count', compute='_compute_stats', store=True)
    count_margin_c = fields.Integer(string='Profit C Count', compute='_compute_stats', store=True)
    profit_a = fields.Float(string='Profit A', compute='_compute_stats', store=True)
    profit_b = fields.Float(string='Profit B', compute='_compute_stats', store=True)
    profit_c = fields.Float(string='Profit C', compute='_compute_stats', store=True)

    # Category 3 — Quantity ABC
    count_qty_a = fields.Integer(string='Quantity A Count', compute='_compute_stats', store=True)
    count_qty_b = fields.Integer(string='Quantity B Count', compute='_compute_stats', store=True)
    count_qty_c = fields.Integer(string='Quantity C Count', compute='_compute_stats', store=True)
    qty_a = fields.Float(string='Quantity A', compute='_compute_stats', store=True)
    qty_b = fields.Float(string='Quantity B', compute='_compute_stats', store=True)
    qty_c = fields.Float(string='Quantity C', compute='_compute_stats', store=True)

    currency_id = fields.Many2one(
        'res.currency', string='Currency',
        default=lambda self: self.env.company.currency_id,
    )
    company_id = fields.Many2one(
        'res.company', string='Company',
        default=lambda self: self.env.company,
    )

    # ─── Constraints ──────────────────────────────────────────
    @api.constrains('date_from', 'date_to')
    def _check_dates(self):
        for rec in self:
            if rec.date_from and rec.date_to and rec.date_from > rec.date_to:
                raise ValidationError(_("'Date From' must be before 'Date To'."))

    @api.constrains('threshold_a', 'threshold_b')
    def _check_thresholds(self):
        for rec in self:
            if not (0 < rec.threshold_a < rec.threshold_b < THRESHOLD_MAX):
                raise ValidationError(
                    _("Thresholds must satisfy 0 < A < B < 100 (got A=%(a)s, B=%(b)s).",
                      a=rec.threshold_a, b=rec.threshold_b)
                )

    # ─── Aggregate KPIs ───────────────────────────────────────
    @api.depends('line_ids', 'line_ids.abc_class', 'line_ids.margin_abc_class',
                 'line_ids.qty_abc_class', 'line_ids.matrix_class',
                 'line_ids.total_revenue', 'line_ids.gross_profit',
                 'line_ids.total_qty', 'line_ids.total_cost', 'line_ids.order_count')
    def _compute_stats(self):
        for rec in self:
            lines = rec.line_ids

            # Overall
            rec.total_revenue = sum(lines.mapped('total_revenue'))
            rec.total_cost = sum(lines.mapped('total_cost'))
            rec.total_profit = sum(lines.mapped('gross_profit'))
            rec.total_qty = sum(lines.mapped('total_qty'))
            rec.total_orders = sum(lines.mapped('order_count'))
            rec.avg_margin = (rec.total_profit / rec.total_revenue * 100) if rec.total_revenue else 0.0
            rec.total_count = len(lines)
            rec.active_count = len(lines.filtered(lambda l: l.total_revenue > 0 or l.total_qty > 0))
            rec.dead_count = rec.total_count - rec.active_count

            # Single-pass class bucketing (Revenue / Profit / Quantity)
            rev_buckets = {'A': [], 'B': [], 'C': []}
            prof_buckets = {'A': [], 'B': [], 'C': []}
            qty_buckets = {'A': [], 'B': [], 'C': []}
            aaa = ccc = 0
            for l in lines:
                if l.abc_class in rev_buckets:
                    rev_buckets[l.abc_class].append(l.total_revenue)
                if l.margin_abc_class in prof_buckets:
                    prof_buckets[l.margin_abc_class].append(l.gross_profit)
                if l.qty_abc_class in qty_buckets:
                    qty_buckets[l.qty_abc_class].append(l.total_qty)
                if l.matrix_class == 'AAA':
                    aaa += 1
                elif l.matrix_class == 'CCC':
                    ccc += 1

            rec.count_a, rec.count_b, rec.count_c = (len(rev_buckets[k]) for k in 'ABC')
            rec.revenue_a, rec.revenue_b, rec.revenue_c = (sum(rev_buckets[k]) for k in 'ABC')

            rec.count_margin_a, rec.count_margin_b, rec.count_margin_c = (len(prof_buckets[k]) for k in 'ABC')
            rec.profit_a, rec.profit_b, rec.profit_c = (sum(prof_buckets[k]) for k in 'ABC')

            rec.count_qty_a, rec.count_qty_b, rec.count_qty_c = (len(qty_buckets[k]) for k in 'ABC')
            rec.qty_a, rec.qty_b, rec.qty_c = (sum(qty_buckets[k]) for k in 'ABC')

            rec.count_aaa, rec.count_ccc = aaa, ccc

            # Pareto: by definition, Class A covers the first `threshold_a`% of revenue,
            # so the Pareto concentration is simply count_a / total_count.
            rec.pareto_product_pct = (rec.count_a / rec.total_count * 100) if rec.total_count else 0.0

    # ─── Compute pipeline ─────────────────────────────────────
    def action_compute(self):
        """Gather sales, rank products on 3 dimensions, create lines and sync products."""
        self.ensure_one()
        self.line_ids.unlink()

        product_sales = self._gather_sales()
        products = self._gather_products(product_sales)
        if not products:
            self.state = 'done'
            return

        product_data = [self._build_product_row(p, product_sales) for p in products]
        self._assign_abc_classes(product_data, 'total_revenue', 'abc_class', 'rank', 'cum_revenue_pct',
                                 single_pct_key='revenue_pct')
        # Cumulative % is kept in two fields for backwards compatibility
        for row in product_data:
            row['cumulative_pct'] = row['cum_revenue_pct']
        self._assign_abc_classes(product_data, 'gross_profit', 'margin_abc_class', 'margin_rank',
                                 'cum_margin_pct', single_pct_key='margin_share_pct', positive_only=True)
        self._assign_abc_classes(product_data, 'total_qty', 'qty_abc_class', 'qty_rank', 'cum_qty_pct',
                                 single_pct_key='qty_share_pct')

        for row in product_data:
            code = f"{row['abc_class']}{row['margin_abc_class']}{row['qty_abc_class']}"
            info = get_matrix_info(code)
            row['matrix_class'] = code
            row['recommendation_code'] = info['code']
            row['recommendation'] = info['short']
            row['matrix_label'] = info['label']
            row['meaning'] = info['meaning']
            row['department'] = info['department']
            row['detailed_actions'] = '\n'.join(f"• {a}" for a in info['actions'])

        # Display-order cumulatives (sorted by revenue rank) — used by the
        # Analysis Grid tab so the cum-margin / cum-qty columns read monotonically
        # alongside cum-revenue when the list is in revenue order.
        rows_by_rank = sorted(product_data, key=lambda r: r['rank'])
        total_pos_margin = sum(max(r['gross_profit'], 0) for r in rows_by_rank)
        total_qty_disp = sum(r['total_qty'] for r in rows_by_rank)
        cum_margin_run = cum_qty_run = 0.0
        for row in rows_by_rank:
            cum_margin_run += max(row['gross_profit'], 0)
            cum_qty_run += row['total_qty']
            row['cum_margin_in_rev_pct'] = (cum_margin_run / total_pos_margin * 100) if total_pos_margin else 0.0
            row['cum_qty_in_rev_pct'] = (cum_qty_run / total_qty_disp * 100) if total_qty_disp else 0.0

        lines = self.env['abc.analysis.line'].create(product_data)
        self.state = 'done'
        self._sync_product_abc_summary(lines)

    # ─── action_compute helpers ───────────────────────────────
    def _gather_sales(self):
        """Aggregate qty/revenue/orders by product for the analysis period."""
        # Odoo 17+ dropped the 'done' (locked) sale-order state; locking is now a
        # separate `locked` boolean, so confirmed orders are just state == 'sale'.
        domain = [
            ('order_id.state', '=', 'sale'),
            ('order_id.date_order', '>=', self.date_from),
            ('order_id.date_order', '<=', self.date_to),
            ('order_id.company_id', '=', self.company_id.id),
        ]
        if self.categ_ids:
            domain.append(('product_id.categ_id', 'in', self.categ_ids.ids))

        sale_lines = self.env['sale.order.line'].search(domain)
        result = {}
        for line in sale_lines:
            entry = result.setdefault(line.product_id.id, {'qty': 0.0, 'revenue': 0.0, 'orders': set()})
            entry['qty'] += line.product_uom_qty
            entry['revenue'] += line.price_subtotal
            entry['orders'].add(line.order_id.id)
        return result

    def _gather_products(self, product_sales):
        """Return the product.product recordset to analyze."""
        if not self.include_all_products:
            return self.env['product.product'].browse(list(product_sales))

        domain = [('active', '=', True), ('sale_ok', '=', True)]
        if self.categ_ids:
            domain.append(('categ_id', 'in', self.categ_ids.ids))
        if self.product_type == 'goods':
            # Odoo 19 merged the old 'product' (storable) type into 'consu';
            # storable items are now flagged via is_storable, type == 'consu'.
            domain.append(('type', '=', 'consu'))
        elif self.product_type != 'all':
            domain.append(('type', '=', self.product_type))
        return self.env['product.product'].search(domain)

    def _build_product_row(self, product, product_sales):
        sales = product_sales.get(product.id, {'qty': 0.0, 'revenue': 0.0, 'orders': ()})
        qty = sales['qty']
        revenue = sales['revenue']
        cost = qty * product.standard_price
        profit = revenue - cost

        tmpl = product.product_tmpl_id
        brand = getattr(tmpl, 'brand_id', False)
        color_attrs = product.product_template_attribute_value_ids.filtered(
            lambda v: v.attribute_id.name and v.attribute_id.name.lower() in ('color', 'rang', 'цвет')
        )

        return {
            'product_id': product.id,
            'product_color': ', '.join(color_attrs.mapped('name')) if color_attrs else '',
            'brand': brand.name if brand else '',
            'categ_id': product.categ_id.id,
            'uom_id': product.uom_id.id,
            'total_qty': qty,
            'total_revenue': revenue,
            'total_cost': cost,
            'gross_profit': profit,
            'margin_pct': (profit / revenue * 100) if revenue else 0.0,
            'order_count': len(sales['orders']),
            'analysis_id': self.id,
        }

    def _assign_abc_classes(self, rows, value_key, class_key, rank_key, cum_pct_key,
                            single_pct_key=None, positive_only=False):
        """Sort rows by `value_key` desc and assign A/B/C + rank + cumulative %.

        positive_only=True → the cumulative total for % calculation only counts
        positive contributions (used for profit so loss-makers don't inflate the %).
        """
        sorted_rows = sorted(rows, key=lambda r: r[value_key], reverse=True)
        total = sum((max(r[value_key], 0) if positive_only else r[value_key]) for r in sorted_rows)
        cum = 0.0
        for i, row in enumerate(sorted_rows):
            prev_pct = (cum / total * 100) if total else 0.0
            if prev_pct < self.threshold_a:
                row[class_key] = 'A'
            elif prev_pct < self.threshold_b:
                row[class_key] = 'B'
            else:
                row[class_key] = 'C'
            row[rank_key] = i + 1
            if single_pct_key:
                row[single_pct_key] = (row[value_key] / total * 100) if total else 0.0
            contribution = max(row[value_key], 0) if positive_only else row[value_key]
            cum += contribution
            row[cum_pct_key] = (cum / total * 100) if total else 0.0

    def _sync_product_abc_summary(self, lines):
        """Snapshot the latest matrix code + action onto each product.template.

        Called right after a compute so the product form always reflects the
        most recent analysis. A newer analysis (later `date_to`) wins.
        """
        if not lines:
            return

        # Pick one line per template (prefer the highest-revenue in case of duplicates)
        tmpl_to_line = {}
        for line in lines.sorted(lambda l: l.total_revenue, reverse=True):
            tmpl = line.product_id.product_tmpl_id
            if tmpl and tmpl.id not in tmpl_to_line:
                tmpl_to_line[tmpl.id] = line

        if not tmpl_to_line:
            return

        # Skip templates that already have a newer snapshot
        templates = self.env['product.template'].sudo().browse(list(tmpl_to_line))
        existing = {t.id: t.abc_last_analysis_date for t in templates}

        for tmpl_id, line in tmpl_to_line.items():
            prev_date = existing.get(tmpl_id)
            if prev_date and self.date_to and prev_date > self.date_to:
                continue
            # Write False (not '') for empty strings so search domains
            # like `abc_last_matrix != False` work reliably.
            self.env['product.template'].sudo().browse(tmpl_id).write({
                'abc_last_matrix': line.matrix_class or False,
                'abc_last_label': line.matrix_label or False,
                'abc_last_meaning': line.meaning or False,
                'abc_last_department': line.department or False,
                'abc_last_actions': line.detailed_actions or False,
                'abc_last_revenue_class': line.abc_class or False,
                'abc_last_profit_class': line.margin_abc_class or False,
                'abc_last_qty_class': line.qty_abc_class or False,
                'abc_last_analysis_id': self.id,
                'abc_last_analysis_date': self.date_to,
            })

    # ─── Quick period presets ─────────────────────────────────
    def _set_period(self, date_from, date_to, label):
        self.ensure_one()
        self.date_from = date_from
        self.date_to = date_to
        if not self.name or self.name.startswith('ABC Analysis - '):
            self.name = f"ABC Analysis · {label}"

    def action_period_this_month(self):
        today = date.today()
        self._set_period(today.replace(day=1), today, today.strftime('%B %Y'))

    def action_period_last_month(self):
        today = date.today()
        last_prev = today.replace(day=1) - timedelta(days=1)
        self._set_period(last_prev.replace(day=1), last_prev, last_prev.strftime('%B %Y'))

    def action_period_this_quarter(self):
        today = date.today()
        q_month = ((today.month - 1) // 3) * 3 + 1
        self._set_period(today.replace(month=q_month, day=1), today,
                         f"Q{(q_month - 1) // 3 + 1} {today.year}")

    def action_period_this_year(self):
        today = date.today()
        self._set_period(today.replace(month=1, day=1), today, str(today.year))

    def action_period_last_30(self):
        today = date.today()
        self._set_period(today - timedelta(days=30), today, 'Last 30 days')

    def action_period_last_7(self):
        today = date.today()
        self._set_period(today - timedelta(days=7), today, 'Last 7 days')

    # ─── Workflow actions ─────────────────────────────────────
    def action_reset(self):
        self.line_ids.unlink()
        self.state = 'draft'

    def action_export_excel(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_url',
            'url': f'/abc_analysis/export/{self.id}',
            'target': 'new',
        }

    def action_view_stars(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Star Products (AAA)'),
            'res_model': 'abc.analysis.line',
            'view_mode': 'list,form',
            'domain': [('analysis_id', '=', self.id), ('matrix_class', '=', 'AAA')],
        }

    def action_view_dead_stock(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': _('Dead Stock Candidates (CCC)'),
            'res_model': 'abc.analysis.line',
            'view_mode': 'list,form',
            'domain': [('analysis_id', '=', self.id), ('matrix_class', '=', 'CCC')],
        }
