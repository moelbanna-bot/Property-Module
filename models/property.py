from email.policy import default

from odoo import models,fields,api
from odoo.exceptions import ValidationError

class Property(models.Model):
    _name = 'property'

    ref = fields.Char(default="New", readonly=True)
    name = fields.Char(string='Name')
    address = fields.Char(string='Address')
    price = fields.Float(string='Price')
    description = fields.Text(string='Description')
    bedrooms = fields.Integer(string='Bedrooms')
    bathrooms = fields.Integer(string='Bathrooms')
    area = fields.Float(string='Area (sq ft)')
    garden = fields.Boolean(string='Garden')
    owner_id = fields.Many2one('owner', string='Owner')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('sold', 'Sold'),
        ('closed','Closed')
    ], string='State', default='draft')

    @api.model
    def create(self, vals):
        res = super(Property, self).create(vals)
        # if not res['name']:
        #     raise ValidationError("Property name must be at least 3 characters long.")
        if res.ref == 'New':
            res.ref = self.env['ir.sequence'].next_by_code('property_ref')
        return res

    def draft_action(self):
        for rec in self:
            rec.state = 'draft'


    def pending_action(self):
        for rec in self:
            rec.state = 'pending'

    def sold_action(self):
        for rec in self:
            rec.state = 'sold'

    def closed_action(self):
        for rec in self:
            rec.state = 'closed'