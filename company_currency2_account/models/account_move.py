from odoo import fields, models

class AccountMove(models.Model):
    _inherit = "account.move"
    company_currency2_id = fields.Many2one(
        string='Company Secondary Currency',
        related='company_id.currency2_id', readonly=True,
    )