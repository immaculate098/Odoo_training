from odoo import models, fields

class VendorRegistration(models.Model):
    _name = 'vendor.registration'
    _description= 'vendor Registration Form'

    business_name = fields.Char(string='Business Name', required=True)
    owner_name = fields.Char(string='Owner\'s Name,required=True')
    product_categories = fields.Many2many('product.category',string='Product Categories')
    bank_details = fields.Text(string = 'Bank Details', required=True)


    
