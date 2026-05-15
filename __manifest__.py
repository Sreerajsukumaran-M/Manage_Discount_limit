# -*- coding: utf-8 -*-
{
    'name': 'Discount Limit',
    'version': '1.0',
    'summary': 'Discount Limit check',
    'category': 'Real Estate',
    'depends': ['product','sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_config_settings.xml',
    ],
    'installable': True,
    'application': True,
}