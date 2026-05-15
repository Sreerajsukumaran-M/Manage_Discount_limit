# -*- coding: utf-8 -*-
from datetime import timedelta

from odoo import fields, models
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'
    def action_confirm(self):
        res =super().action_confirm()
        maximum_discount= int(self.env['ir.config_parameter'].sudo().get_param('res_config_settings.Discount_limit'))

        day_date = fields.Datetime.now() - timedelta(days=30)
        price_unit = self.env['sale.order'].search(
            [('partner_id', '=', self.partner_id), ('state', '=', 'sale'),
                 ('date_order', '>=', day_date)]).mapped('order_line.price_unit')

        for val in range(len(price_unit)):
            if price_unit[val] < 0:
                price_unit[val] = 0

        total_price = sum(price_unit)

        sub_total =self.env['sale.order'].search(
            [('partner_id', '=', self.partner_id), ('state', '=', 'sale'),
             ('date_order', '>=', day_date)]).mapped('order_line.price_subtotal')
        for val in range(len(sub_total)):
            if sub_total[val] < 0:
                sub_total[val] = -1*sub_total[val]

        total_sub_total = sum(sub_total)

        discount_difference= total_sub_total - total_price

        if maximum_discount < discount_difference:
            raise UserError("maximum_discount limit reached")

        return res