# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError
from datetime import date, timedelta
from dateutil.relativedelta import relativedelta
import calendar
import logging

_logger = logging.getLogger(__name__)


class AbcMonthlyReport(models.Model):
    _name = 'abc.monthly.report'
    _description = 'ABC Monthly Report'
    _order = 'year desc, month desc'

    name = fields.Char(
        string='Report Name',
        compute='_compute_name',
        store=True
    )
    month = fields.Selection([
        ('1', 'January'), ('2', 'February'), ('3', 'March'),
        ('4', 'April'),   ('5', 'May'),       ('6', 'June'),
        ('7', 'July'),    ('8', 'August'),    ('9', 'September'),
        ('10', 'October'),('11', 'November'), ('12', 'December'),
    ], string='Start Month', required=True)
    year = fields.Integer(string='Start Year', required=True)
    month_span = fields.Integer(
        string='Month Span',
        default=1,
        required=True,
        help='Number of consecutive months the report covers. '
             '1 = single month (default), 3 = quarter, 12 = full year.'
    )
    date_from = fields.Date(string='Date From', compute='_compute_dates', store=True)
    date_to   = fields.Date(string='Date To',   compute='_compute_dates', store=True)

    analysis_id = fields.Many2one(
        'abc.analysis',
        string='Linked Analysis',
        ondelete='set null'
    )
    state = fields.Selection([
        ('pending',  'Pending'),
        ('done',     'Generated'),
        ('error',    'Error'),
    ], string='Status', default='pending')
    error_msg = fields.Text(string='Error Message')

    threshold_a = fields.Float(string='Threshold A (%)', default=80.0)
    threshold_b = fields.Float(string='Threshold B (%)', default=95.0)
    categ_ids   = fields.Many2many(
        'product.category', 'abc_monthly_categ_rel',
        string='Categories'
    )
    product_type = fields.Selection([
        ('all', 'All Products'),
        ('goods', 'Goods'),
        ('service', 'Services'),
        ('combo', 'Combos'),
    ], string='Product Type', default='all', required=True)
    company_id  = fields.Many2one(
        'res.company', string='Company',
        default=lambda self: self.env.company
    )
    currency_id = fields.Many2one(
        related='company_id.currency_id', string='Currency', store=True
    )

    # ── Aggregated KPIs (copied from analysis after compute) ──
    total_revenue = fields.Float(related='analysis_id.total_revenue', store=True)
    count_a       = fields.Integer(related='analysis_id.count_a', store=True)
    count_b       = fields.Integer(related='analysis_id.count_b', store=True)
    count_c       = fields.Integer(related='analysis_id.count_c', store=True)
    revenue_a     = fields.Float(related='analysis_id.revenue_a', store=True)
    revenue_b     = fields.Float(related='analysis_id.revenue_b', store=True)
    revenue_c     = fields.Float(related='analysis_id.revenue_c', store=True)

    _unique_month_year_span_company = models.Constraint(
        'UNIQUE(month, year, month_span, company_id)',
        'A report with this start month, year, span and company already exists.',
    )

    @api.constrains('month_span')
    def _check_month_span(self):
        for rec in self:
            if rec.month_span < 1 or rec.month_span > 24:
                raise UserError(_('Month Span must be between 1 and 24.'))

    @api.depends('month', 'year', 'month_span')
    def _compute_name(self):
        month_names = dict(self._fields['month'].selection)
        for rec in self:
            if not (rec.month and rec.year):
                rec.name = _('ABC Monthly Report')
                continue

            span = max(rec.month_span or 1, 1)
            start_m, start_y = int(rec.month), rec.year
            start_dt = date(start_y, start_m, 1)
            end_dt = start_dt + relativedelta(months=span - 1)
            end_m, end_y = end_dt.month, end_dt.year

            if span == 1:
                rec.name = f"ABC — {month_names.get(rec.month, '')} {start_y}"
            elif span == 12 and start_m == 1:
                rec.name = f"ABC — {start_y} (Full Year)"
            elif span == 3 and start_m in (1, 4, 7, 10):
                q = (start_m - 1) // 3 + 1
                rec.name = f"ABC — Q{q} {start_y}"
            elif start_y == end_y:
                start_label = month_names.get(str(start_m), '')[:3]
                end_label = month_names.get(str(end_m), '')[:3]
                rec.name = f"ABC — {start_label}-{end_label} {start_y}"
            else:
                start_label = month_names.get(str(start_m), '')[:3]
                end_label = month_names.get(str(end_m), '')[:3]
                rec.name = f"ABC — {start_label} {start_y} → {end_label} {end_y}"

    @api.depends('month', 'year', 'month_span')
    def _compute_dates(self):
        for rec in self:
            if rec.month and rec.year:
                span = max(rec.month_span or 1, 1)
                m, y = int(rec.month), rec.year
                start = date(y, m, 1)
                end_dt = start + relativedelta(months=span - 1)
                last_day = calendar.monthrange(end_dt.year, end_dt.month)[1]
                rec.date_from = start
                rec.date_to   = date(end_dt.year, end_dt.month, last_day)
            else:
                rec.date_from = False
                rec.date_to   = False

    # ── Generate the underlying abc.analysis for this month ──
    def action_generate(self):
        for rec in self:
            try:
                # Remove old analysis if exists
                if rec.analysis_id:
                    rec.analysis_id.unlink()

                analysis = self.env['abc.analysis'].create({
                    'name':        rec.name,
                    'date_from':   rec.date_from,
                    'date_to':     rec.date_to,
                    'categ_ids':   [(6, 0, rec.categ_ids.ids)],
                    'threshold_a': rec.threshold_a,
                    'threshold_b': rec.threshold_b,
                    'company_id':  rec.company_id.id,
                    'product_type': rec.product_type,
                })
                analysis.action_compute()

                rec.write({
                    'analysis_id': analysis.id,
                    'state': 'done',
                    'error_msg': False,
                })
                _logger.info("ABC Monthly Report generated: %s", rec.name)
            except Exception as e:
                rec.write({'state': 'error', 'error_msg': str(e)})
                _logger.error("ABC Monthly Report error for %s: %s", rec.name, e)

    def action_view_analysis(self):
        self.ensure_one()
        if not self.analysis_id:
            raise UserError("No analysis linked. Please generate first.")
        return {
            'type': 'ir.actions.act_window',
            'name': self.name,
            'res_model': 'abc.analysis',
            'res_id': self.analysis_id.id,
            'view_mode': 'form',
        }

    def action_export_excel(self):
        self.ensure_one()
        if not self.analysis_id:
            raise UserError("Generate the report first.")
        return {
            'type': 'ir.actions.act_url',
            'url': f'/abc_analysis/export/{self.analysis_id.id}',
            'target': 'new',
        }

    # ════════════════════════════════════════════════════════
    #  CRON — runs on 1st of every month
    # ════════════════════════════════════════════════════════
    @api.model
    def cron_generate_monthly_report(self):
        """
        Scheduled action: auto-creates & computes the report
        for the last N complete calendar months where N is the configured
        `abc_analysis.month_span` system parameter (default 1).

        Example (today = 2026-04-01, span=3) → report covers Jan-Mar 2026,
        with start_month=1, start_year=2026, month_span=3.
        """
        today = date.today()
        # Get configured span (default 1)
        ICP = self.env['ir.config_parameter'].sudo()
        try:
            span = max(int(ICP.get_param('abc_analysis.month_span', '1')), 1)
        except (TypeError, ValueError):
            span = 1
        def_type = ICP.get_param('abc_analysis.product_type', 'all')

        # Last complete month = this month - 1
        last_complete = today.replace(day=1) - timedelta(days=1)
        # Start of the range = last_complete - (span-1) months
        start_of_range = (last_complete.replace(day=1)
                          - relativedelta(months=span - 1))
        month_str = str(start_of_range.month)
        year = start_of_range.year

        for company in self.env['res.company'].search([]):
            existing = self.search([
                ('month', '=', month_str),
                ('year',  '=', year),
                ('month_span', '=', span),
                ('company_id', '=', company.id),
            ])
            if existing:
                _logger.info(
                    "ABC Monthly Report already exists for %s/%s span=%s company %s",
                    month_str, year, span, company.name
                )
                continue

            report = self.with_company(company).create({
                'month':       month_str,
                'year':        year,
                'month_span':  span,
                'company_id':  company.id,
                'product_type': def_type,
            })
            report.action_generate()

        _logger.info(
            "ABC Monthly Cron completed: start=%s/%s span=%s",
            month_str, year, span
        )


class AbcMonthlySettings(models.TransientModel):
    """
    Transient model for configuring the monthly cron defaults:
    thresholds and categories applied to all auto-generated reports.
    """
    _name = 'abc.monthly.settings'
    _description = 'ABC Monthly Report Settings'

    threshold_a   = fields.Float('Threshold A (%)', default=80.0)
    threshold_b   = fields.Float('Threshold B (%)', default=95.0)
    categ_ids     = fields.Many2many('product.category', string='Categories (leave blank = all)')
    product_type  = fields.Selection([
        ('all', 'All Products'),
        ('goods', 'Goods'),
        ('service', 'Services'),
        ('combo', 'Combos'),
    ], string='Product Type', default='all', required=True)
    month_span    = fields.Integer(
        'Month Span',
        default=1,
        required=True,
        help='How many consecutive months each scheduled report should cover. '
             '1 = single month (default), 3 = quarter, 12 = full year.'
    )
    generate_now  = fields.Boolean('Also generate now', default=False)

    @api.model
    def default_get(self, fields_list):
        """Pre-fill from stored system parameters so the form reflects current config."""
        res = super().default_get(fields_list)
        ICP = self.env['ir.config_parameter'].sudo()
        if 'threshold_a' in fields_list:
            try:
                res['threshold_a'] = float(ICP.get_param('abc_analysis.threshold_a', '80.0'))
            except (TypeError, ValueError):
                pass
        if 'threshold_b' in fields_list:
            try:
                res['threshold_b'] = float(ICP.get_param('abc_analysis.threshold_b', '95.0'))
            except (TypeError, ValueError):
                pass
        if 'product_type' in fields_list:
            res['product_type'] = ICP.get_param('abc_analysis.product_type', 'all')
        if 'month_span' in fields_list:
            try:
                res['month_span'] = max(int(ICP.get_param('abc_analysis.month_span', '1')), 1)
            except (TypeError, ValueError):
                res['month_span'] = 1
        return res

    @api.constrains('month_span')
    def _check_month_span(self):
        for rec in self:
            if rec.month_span < 1 or rec.month_span > 24:
                raise UserError(_('Month Span must be between 1 and 24.'))

    def action_save(self):
        """Save thresholds to system params and optionally trigger cron now."""
        ICP = self.env['ir.config_parameter'].sudo()
        ICP.set_param('abc_analysis.threshold_a', str(self.threshold_a))
        ICP.set_param('abc_analysis.threshold_b', str(self.threshold_b))
        ICP.set_param('abc_analysis.product_type', self.product_type)
        ICP.set_param('abc_analysis.month_span', str(max(self.month_span or 1, 1)))

        if self.generate_now:
            self.env['abc.monthly.report'].cron_generate_monthly_report()

        return {'type': 'ir.actions.act_window_close'}
