
from odoo import models, fields, api


class RealEstate(models.Model):
    _name = 'real_estate_property'
    _description = 'real estate property for advertisement'

    name = fields.Char()
    description = fields.Text()
    price = fields.Float()
    
  
