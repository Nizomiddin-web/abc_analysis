# -*- coding: utf-8 -*-
from odoo import models, fields, api


class AbcAnalysisLine(models.Model):
    _name = 'abc.analysis.line'
    _description = 'ABC Analysis Line'
    _order = 'rank asc'

    analysis_id = fields.Many2one(
        'abc.analysis',
        string='Analysis',
        required=True,
        ondelete='cascade'
    )
    rank = fields.Integer(string='#', readonly=True)
    product_id = fields.Many2one(
        'product.product',
        string='Product',
        readonly=True
    )
    product_code = fields.Char(
        related='product_id.default_code',
        string='Internal Reference',
        store=True
    )
    categ_id = fields.Many2one(
        'product.category',
        string='Category',
        readonly=True
    )
    uom_id = fields.Many2one(
        'uom.uom',
        string='Unit',
        readonly=True
    )
    total_qty = fields.Float(
        string='Qty Sold',
        digits=(16, 2),
        readonly=True
    )
    product_color = fields.Char(
        string='Color',
        readonly=True
    )
    total_cost = fields.Float(
        string='Total Cost',
        digits=(16, 2),
        readonly=True
    )
    gross_profit = fields.Float(
        string='Gross Profit',
        digits=(16, 2),
        readonly=True
    )
    margin_pct = fields.Float(
        string='Margin %',
        digits=(5, 2),
        readonly=True
    )
    total_revenue = fields.Float(
        string='Revenue',
        digits=(16, 2),
        readonly=True
    )
    revenue_pct = fields.Float(
        string='% Revenue',
        digits=(5, 2),
        readonly=True
    )
    cumulative_pct = fields.Float(
        string='Cumulative %',
        digits=(5, 2),
        readonly=True
    )
    order_count = fields.Integer(
        string='# Orders',
        readonly=True
    )
    abc_class = fields.Selection([
        ('A', 'A - High Value'),
        ('B', 'B - Medium Value'),
        ('C', 'C - Low Value'),
    ], string='Revenue Class', readonly=True)

    margin_rank = fields.Integer(string='Margin Rank', readonly=True)
    qty_rank = fields.Integer(string='Quantity Rank', readonly=True)
    margin_abc_class = fields.Selection([
        ('A', 'A - High Margin'),
        ('B', 'B - Medium Margin'),
        ('C', 'C - Low Margin'),
    ], string='Margin Class', readonly=True)

    qty_abc_class = fields.Selection([
        ('A', 'A - High Qty'),
        ('B', 'B - Medium Qty'),
        ('C', 'C - Low Qty'),
    ], string='Quantity Class', readonly=True)

    brand = fields.Char(string='Brand', readonly=True)
    matrix_class = fields.Char(string='Matrix (ABC)', readonly=True, help="Revenue + Profit + Qty Classes")
    
    cum_revenue_pct = fields.Float(string='Cum. Revenue %', readonly=True)
    cum_margin_pct = fields.Float(string='Cum. Margin %', readonly=True)
    cum_qty_pct = fields.Float(string='Cum. Quantity %', readonly=True)

    # Display-order cumulatives: running shares when products are listed in
    # revenue-rank order. Used by the Analysis Grid tab (and the Excel export)
    # so that all three "cumulative" columns read monotonically in that view.
    cum_margin_in_rev_pct = fields.Float(
        string='Cum. Margin % (by Rev rank)', digits=(5, 2), readonly=True,
        help='Cumulative share of total positive profit contributed by products '
             'up to and including this row, when the list is sorted by revenue rank.'
    )
    cum_qty_in_rev_pct = fields.Float(
        string='Cum. Qty % (by Rev rank)', digits=(5, 2), readonly=True,
        help='Cumulative share of total quantity contributed by products '
             'up to and including this row, when the list is sorted by revenue rank.'
    )

    margin_share_pct = fields.Float(
        string='% Margin', digits=(5, 2), readonly=True,
        help='Individual gross-profit share of total positive profit.'
    )
    qty_share_pct = fields.Float(
        string='% Quantity', digits=(5, 2), readonly=True,
        help='Individual quantity share of total quantity sold.'
    )
    
    recommendation = fields.Text(string='Recommendation', readonly=True)
    matrix_label = fields.Char(
        string='Matrix Label',
        readonly=True,
        help="Short Uzbek name of the matrix combination (e.g. Qahramon, Yulduz Nomzodi)."
    )
    meaning = fields.Text(
        string="Ma'no",
        readonly=True,
        help="Description of what this 3-letter matrix code means."
    )
    department = fields.Char(
        string="Mas'ul bo'lim",
        readonly=True,
        help="Responsible team for acting on this product category."
    )
    detailed_actions = fields.Text(
        string='Aniq tavsiyalar',
        readonly=True,
        help="Specific recommended actions for this matrix combination."
    )
    recommendation_code = fields.Selection([
        ('star', 'Star'),
        ('premium', 'Premium'),
        ('high_value', 'High Value'),
        ('popular_low_margin', 'Popular, Low Margin'),
        ('solid', 'Solid'),
        ('slow_high_value', 'Slow, High Value'),
        ('commodity', 'Commodity'),
        ('volume_driver', 'Volume Driver'),
        ('cash_cow_risk', 'Revenue at Risk'),
        ('profit_leader', 'Profit Leader'),
        ('hidden_gem', 'Hidden Gem'),
        ('niche_profit', 'Niche Profit'),
        ('balanced', 'Balanced'),
        ('standard', 'Standard'),
        ('mid_slow', 'Mid Slow'),
        ('high_volume_low_margin', 'Bulk, Low Margin'),
        ('ok_filler', 'Filler'),
        ('review', 'Review'),
        ('rising_star', 'Rising Star'),
        ('margin_winner', 'Margin Winner'),
        ('niche_premium', 'Niche Premium'),
        ('bulk_seller', 'Bulk Seller'),
        ('fair', 'Fair'),
        ('weak', 'Weak'),
        ('volume_no_value', 'Volume, No Value'),
        ('tail', 'Long Tail'),
        ('discontinue', 'Discontinue'),
    ], string='Action', readonly=True)

    currency_id = fields.Many2one(
        related='analysis_id.currency_id',
        string='Currency',
        store=True
    )

    # Compute color for list view decoration
    @api.model
    def get_class_color(self, abc_class):
        colors = {'A': 'success', 'B': 'warning', 'C': 'danger'}
        return colors.get(abc_class, 'muted')
