from odoo import models, fields

class VendorRegistration(models.Model):
    _name = 'vendor.registration'
    _description= 'vendor Registration Form'
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted')
    ], default='draft', string='Status')

    business_name = fields.Char(string='Business Name', required=True)
    owner_name = fields.Char(string='Owner\'s Name',required=True)
    product_categories = fields.Many2many('product.category',string='Product Categories')
    bank_details = fields.Text(string = 'Bank Details', required=True)

    def action_submit(self):
        self.ensure_one()
        self.write({'state': 'submitted'})  # Add this line
        return {
        'type': 'ir.actions.act_window',
        'name': 'Registered Vendors',
        'res_model': 'vendor.registration',
        'view_mode': 'tree,form',
        'target': 'current',
    }

    def action_cancel(self):
        # Logic to cancel or close the form
        return {
            'type': 'ir.actions.act_window_close',
        }