from odoo import models, fields

class AccountManagerExtension(models.Model):
    _inherit = 'record.manager'  # Inherit from the existing model

    column5 = fields.Char(string='Column 5')  # New field
