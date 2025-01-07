from odoo import models, fields

class Record(models.Model):
    _name = 'record.manager'
    _description = 'Record Manager'

    name = fields.Char(string='Name')
    column1 = fields.Char(string='Column 1')
    column2 = fields.Char(string='Column 2')
    column3 = fields.Char(string='Column 3')
    column4 = fields.Char(string='Column 4')
