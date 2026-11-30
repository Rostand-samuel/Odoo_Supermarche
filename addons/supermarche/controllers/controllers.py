# from odoo import http


# class Supermarche(http.Controller):
#     @http.route('/supermarche/supermarche', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/supermarche/supermarche/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('supermarche.listing', {
#             'root': '/supermarche/supermarche',
#             'objects': http.request.env['supermarche.supermarche'].search([]),
#         })

#     @http.route('/supermarche/supermarche/objects/<model("supermarche.supermarche"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('supermarche.object', {
#             'object': obj
#         })

