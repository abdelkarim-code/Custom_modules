from odoo import api, fields, models

class AccountMoveLine(models.Model):
    _inherit = "account.move.line"
    company_currency_id2 = fields.Many2one(
    'res.currency',
    related='company_id.currency2_id',
    store=True,
    readonly=True,
   )
 

    balance2 = fields.Monetary(
        string='Balance 2',
        currency_field='company_currency_id2',
        compute='_compute_balance2',
        store=True,
        readonly=True,
    )
    debit2 = fields.Monetary(
        string='Debit 2',
        currency_field='company_currency_id2',
        compute='_compute_debit_credit2',
        store=True,
        readonly=True,
    )

    credit2 = fields.Monetary(
        string='Credit 2',
        currency_field='company_currency_id2',
        compute='_compute_debit_credit2',
        store=True,
        readonly=True,
    )
    amount2 = fields.Monetary(
        string='Amount 2',
        currency_field='company_currency_id2',
        compute='_compute_amount2',
        store=True,
        readonly=True,
    )
 # Compute balance2
    @api.depends('balance', 'company_currency_id2', 'is_storno',"move_id.date","move_id.invoice_date")
    def _compute_balance2(self):
        for line in self:
            
            if line.display_type in ('line_section', 'line_note', 'line_subsection') or not line.company_currency_id2:
                line.balance2 = 0.0
               
                continue
            date = line.move_id.invoice_date or line.move_id.date or fields.Date.context_today(line)
            company = line.company_id
            currency2 = line.company_currency_id2

            line.balance2 = company.currency_id._convert(line.balance, currency2, company, date)
          
          
          
            
            
# Compute debit2 and credit2 from balance2
  

    @api.depends('balance2', 'is_storno')
    def _compute_debit_credit2(self):

        for line in self:
            if not line.is_storno:
                line.debit2 = line.balance2 if line.balance2 > 0.0 else 0.0
                line.credit2 = -line.balance2 if line.balance2 < 0.0 else 0.0
            else:
                line.debit2 = line.balance2 if line.balance2 < 0.0 else 0.0
                line.credit2 = -line.balance2 if line.balance2 > 0.0 else 0.0
# Compute amount2 
   

    @api.depends('amount_currency', 'currency_id', 'balance2', 'company_currency_id2', 'move_id.date',"is_storno","move_id.invoice_date")
    def _compute_amount2(self):
      
        for line in self:
            if line.display_type in ('line_section', 'line_note', 'line_subsection') or not line.company_currency_id2:
                line.amount2 = 0.0
                continue
            
            
            if line.currency_id:
                date = line.move_id.invoice_date or line.move_id.date or fields.Date.context_today(line)
                line.amount2 = line.currency_id._convert(
                    line.amount_currency,
                    line.company_currency_id2,
                    line.company_id,
                    date
                )
            else:
                
                line.amount2 = line.balance2
