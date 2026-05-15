# -*- coding: utf-8 -*-
from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    Discount_limit = fields.Integer(string="Maximum Discount Limit", required=True,
                                       config_parameter='res_config_settings.Discount_limit')

    