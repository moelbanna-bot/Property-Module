from odoo import models,fields

class Owner(models.Model):
    _name = 'owner'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Owner'

    name = fields.Char(string='Name')
    contact_number = fields.Char(string='Contact Number',tracking=True)
    email = fields.Char(string='Email')
    property_ids = fields.One2many('property', 'owner_id', string='Properties')
    birth_date = fields.Date(string='Birth Date')
    age = fields.Integer(string='Age', compute='_compute_age')
    is_birthday = fields.Boolean()
    active = fields.Boolean(string='Active', default=True)




    def _compute_age(self):
        for rec in self:
            if rec.birth_date:
                today = fields.Date.today()
                rec.age = today.year - rec.birth_date.year - ((today.month, today.day) < (rec.birth_date.month, rec.birth_date.day))
            else:
                rec.age = 0

    def check_birthdays(self):
        today = fields.Date.today()
        owners = self.search([])
        for owner in owners:
            if owner.birth_date and owner.birth_date.month == today.month and owner.birth_date.day == today.day:
                owner.is_birthday = True
            else:
                owner.is_birthday = False