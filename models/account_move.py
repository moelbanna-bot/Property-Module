from odoo import fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    property_ids = fields.Many2many('property', string='Property')