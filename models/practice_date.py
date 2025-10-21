from odoo import api, fields, models
from odoo.fields import Date


class Practice(models.Model):
    _name="practice"
    _description="Practice Date Field"

    name = fields.Char(string="Name")
    start_date = fields.Date(default=fields.date.today())
    created_at = fields.Date(default=fields.datetime.now())
