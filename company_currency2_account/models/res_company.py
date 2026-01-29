from odoo import fields, models

class ResCompany(models.Model):
    _inherit = "res.company"
    currency2_id=fields.Many2one('res.currency', string='Second Currency', 
                                 help='Secondary currency used for reports and multi-currency operations.')