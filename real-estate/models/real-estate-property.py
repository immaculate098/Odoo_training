-*- coding: utf-8 -*-

from odoo import models, fields, api


class real-estate(models.Model):
    _name = 'real-estate-property'
    _description = 'real estate property for advertisement'

    name = fields.Char()
    description = fields.Text()
    price = fields.Float()
    
  
