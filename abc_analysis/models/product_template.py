# -*- coding: utf-8 -*-
from odoo import models, fields


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    # Snapshot of the product's position in the most recent ABC analysis.
    # Populated by abc.analysis._sync_product_abc_summary after each compute.

    abc_last_matrix = fields.Char(
        string='ABC Matrix',
        readonly=True,
        help="3-letter code from the last ABC analysis (e.g. AAA, AAC, CCC)."
    )
    abc_last_label = fields.Char(
        string='ABC Label',
        readonly=True,
        help="Short Uzbek name of the matrix combination (Qahramon, Yulduz Nomzodi, etc.)."
    )
    abc_last_meaning = fields.Text(
        string="ABC Ma'no",
        readonly=True,
    )
    abc_last_department = fields.Char(
        string="Mas'ul bo'lim",
        readonly=True,
    )
    abc_last_actions = fields.Text(
        string='Aniq tavsiyalar',
        readonly=True,
    )
    abc_last_revenue_class = fields.Selection([
        ('A', 'A - High'),
        ('B', 'B - Medium'),
        ('C', 'C - Low'),
    ], string='Revenue Class', readonly=True)
    abc_last_profit_class = fields.Selection([
        ('A', 'A - High'),
        ('B', 'B - Medium'),
        ('C', 'C - Low'),
    ], string='Profit Class', readonly=True)
    abc_last_qty_class = fields.Selection([
        ('A', 'A - High'),
        ('B', 'B - Medium'),
        ('C', 'C - Low'),
    ], string='Quantity Class', readonly=True)
    abc_last_analysis_id = fields.Many2one(
        'abc.analysis',
        string='Last Analysis',
        readonly=True,
        ondelete='set null',
    )
    abc_last_analysis_date = fields.Date(
        string='Analysis Date',
        readonly=True,
        help="End date of the most recent analysis period that included this product."
    )
