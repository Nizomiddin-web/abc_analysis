{
    'name': 'ABC Product Analysis',
    'version': '19.0.1.0.0',
    'category': 'Inventory/Reporting',
    'summary': '3-D ABC analysis (revenue, profit, quantity) with 27-combination action matrix',
    'description': """
ABC Product Analysis
====================

Classifies products on three independent dimensions — Revenue, Profit and
Quantity — and combines them into a single 3-letter Matrix code (AAA, AAC,
CCC, ...). Each of the 27 combinations is mapped to a specific business
recommendation, responsible team, and detailed action list taken from the
internal "ABC Tahlil — 27 Kombinatsiya" handbook.

Features
--------
* On-demand analysis with configurable period and thresholds (default 80/95).
* Quick-period presets (This Month, Last Month, Quarter, Year, Last 30/7 days).
* Overall dashboard + dedicated tabs per category and a Matrix / Actions view.
* Row click opens a full detail popup with Ma'no and Aniq tavsiyalar.
* Scheduled monthly report with a configurable month span (1–24 months).
* Each product.template records its latest matrix code + recommended action,
  searchable and groupable from the standard Products view.
* Excel export using openpyxl.
* Full translations for Uzbek (Cyrillic) and Russian.
""",
    'author': 'Nura Solar',
    'website': '',
    'depends': ['sale_management', 'stock', 'product'],
    'external_dependencies': {
        'python': ['openpyxl'],
    },
    'data': [
        'security/ir.model.access.csv',
        'views/abc_analysis_views.xml',
        'views/abc_monthly_report_views.xml',
        'views/product_template_views.xml',
        'views/menu.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'abc_analysis/static/src/css/abc_analysis.css',
            'abc_analysis/static/src/js/abc_analysis.js',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
