# from odoo import http
# from odoo.http import request
# import json
#
# class TestApi(http.Controller):
#     @http.route('/api/test', auth="none", methods=['GET'], csrf=False)
#     def test_api(self):
#         print("This is from postman")
#         return "API is working!"
#
#     @http.route('/api/test2', auth="none", methods=['POST'], csrf=False)
#     def test_api2(self,**kwargs):
#         print("This is from postman post request")
#         print({"kwargs" : kwargs})
#         args = request.httprequest.data.decode()
#         vals = json.loads(args)
#         print({"vals":vals})
#
#     @http.route('/api/test2/json', auth="none", methods=['POST'], type= "json" , csrf=False)
#     def test_api2_json(self, **kwargs):
#         print("This is from postman post request with json type")
#         print(kwargs)
#         return kwargs

