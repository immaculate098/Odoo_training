from odoo import models, fields

class VendorRegistration(models.Model):
    _name = 'vendor.registration'
    _description= 'vendor Registration Form'
    # Status Management
    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('cancelled', 'Cancelled')
    ], string='Status', default='draft', tracking=True)
    
    
    business_name = fields.Char(string='Business Name', required=True)
    owner_name = fields.Char(string='Owner\'s Name',required=True)
    product_categories = fields.Many2many('product.category',string='Product Categories')
    bank_details = fields.Text(string = 'Bank Details', required=True)

    # def action_submit(self):
    #     self.ensure_one()
    #     self.write({'state': 'submitted'})  # Add this line
    #     return {
    #     'type': 'ir.actions.act_window',
    #     'name': 'Registered Vendors',
    #     'res_model': 'vendor.registration',
    #     'view_mode': 'tree,form',
    #     'target': 'current',
    # }

    # def action_cancel(self):
        
    #     return {
    #         'type': 'ir.actions.act_window_close',
    #     }
    
    # Button Actions
    def action_submit(self):
        self.state = 'submitted'
    
    def action_cancel(self):
        self.state = 'cancelled'