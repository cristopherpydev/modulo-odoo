# -*- coding: utf-8 -*-
# from odoo import http


# class Cursoaeodoo(http.Controller):
#     @http.route('/cursoaeodoo/cursoaeodoo', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cursoaeodoo/cursoaeodoo/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('cursoaeodoo.listing', {
#             'root': '/cursoaeodoo/cursoaeodoo',
#             'objects': http.request.env['cursoaeodoo.cursoaeodoo'].search([]),
#         })

#     @http.route('/cursoaeodoo/cursoaeodoo/objects/<model("cursoaeodoo.cursoaeodoo"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cursoaeodoo.object', {
#             'object': obj
#         })

