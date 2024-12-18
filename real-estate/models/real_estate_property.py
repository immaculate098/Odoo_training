
from odoo import models, fields, api


class RealEstate(models.Model):
    _name = 'real_estate_property'
    _description = 'real estate property for advertisement'

    name = fields.Char('Estate Name', required=True, translate=True)
    description = fields.Text('Estate Description', required=True, translate=True)
    postcode = fields.Char('Estate Postcode', required=True)
    date_availability = fields.Date('Estate Available On', default=True)
    expected_price = fields.Float('Estate Expected Price', required=True)
    selling_price = fields.Float('Estate Selling Price')
    bedrooms = fields.Integer('Bedrooms', default=10)
    living_area = fields.Integer('Living Area', default=10)
    facades = fields.Integer('Facades', default=10)
    garage = fields.Boolean('Garage', default=True)
    garden = fields.Boolean('Garden', default=True)
    garden_area = fields.Integer('Garden Area', default=10)
    garden_orientation = fields.Selection(
        string='Garden Orientation',
        selection=[('north','North'),('south','South'),('east','East'),('west','West')]
        )
    
  
