# from odoo import http
# from odoo.http import request

# class UserFormController(http.Controller):
#     @http.route('/submit/user_form', type='http', auth="public", methods=['POST'], website=True)
#     def submit_user_form(self, **post):
#         request.env['user.form'].sudo().create({
#             'name': post.get('name'),
#             'second_name': post.get('second_name'),
#             'message': post.get('message'),
#             'contact': post.get('contact'),
#         })
#         return request.render("my_form_module.user_form_page", {'success': True})
