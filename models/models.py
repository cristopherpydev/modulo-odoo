# -*- coding: utf-8 -*-

from odoo import models, fields, api


# class cursoaeodoo(models.Model):
#     _name = 'cursoaeodoo.cursoaeodoo'
#     _description = 'cursoaeodoo.cursoaeodoo'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

class TestModel(models.Model):
    '''Test model mapped into the database.'''
    _name = "test_model" 
    _description = "Test Model"

    name = fields.Char(required=True) #python char field represented as an unicode str and a SQL VARCHAR
    description = fields.Text()
    postcode = fields.Char()
    date_availabillity = fields.Date()
    expected_price = fields.Float(required=True)
    selling_price = fields.Float()
    bedrooms = fields.Integer()
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garden_orientation = fields.Selection(selection=[('north', 'North'),('south', 'South'),('east','East'),('west', 'West')])


    
    #AUTOMATIC FIELDS THAT ARE ALWAYS CREATED BY A MODULE
    #----------------------LISTED ABOVE --------------------
    #create_date
    #id
    #create_uid
    #write_date
    #write_uid


