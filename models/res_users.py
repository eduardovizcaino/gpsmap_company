import datetime
import requests
import random
from dateutil.relativedelta import relativedelta
from odoo import http, api, fields, models, _
from odoo.http import request


class res_users(models.Model):
    _inherit = "res.users"

    partner_ids = fields.Many2many(
        'res.partner',
        'res_partner_related_rel',  # tabla relacional
        'partner_id',               # columna origen
        'related_partner_id',       # columna destino
        string='Contactos Relacionados'
    )