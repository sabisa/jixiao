# from odoo import http


# class Jixiao(http.Controller):
#     @http.route('/jixiao/jixiao', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/jixiao/jixiao/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('jixiao.listing', {
#             'root': '/jixiao/jixiao',
#             'objects': http.request.env['jixiao.jixiao'].search([]),
#         })

#     @http.route('/jixiao/jixiao/objects/<model("jixiao.jixiao"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('jixiao.object', {
#             'object': obj
#         })

