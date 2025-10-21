import json
from odoo import http
from odoo.http import request


class PropertyApi(http.Controller):
    @http.route('/api/v1/<int:property_id>', auth="none", methods=['GET'], csrf=False)
    def get_property(self, property_id):
        property_record = request.env['property'].sudo().browse(property_id)
        if not property_record.exists():
            return http.Response(
                json.dumps({'error': 'Property not found'}),
                content_type='application/json',
                status=500
            )

        property_data = {
            'id': property_record.id,
            'ref': property_record.ref,
            'name': property_record.name,
            'address': property_record.address,
            'price': property_record.price,
            'description': property_record.description,
            'bedrooms': property_record.bedrooms,
            'bathrooms': property_record.bathrooms,
            'area': property_record.area,
            'garden': property_record.garden,
            'owner_id': property_record.owner_id.id if property_record.owner_id else None,
            'state': property_record.state,
        }
        return http.request.make_json_response(property_data)

    @http.route('/api/v1/properties', auth="none", methods=['POST'], type="json" , csrf=False)
    def create_property(self, **kwargs):
        try:
            property_data = {
                'name': kwargs.get('name')
            }
            new_property = request.env['property'].sudo().create(property_data)
            return http.request.make_json_response({
                'message': 'Property created successfully',
                'property_id': new_property.id
            })
        except Exception as e:
            return http.Response(
                json.dumps({'error': e}),
                content_type='application/json',
                status=500
            )

    @http.route('/api/v1/<int:property_id>' , auth="none", methods=['PUT'], type="json" , csrf=False)
    def update_property(self, property_id, **kwargs):
        property_record = request.env['property'].sudo().browse(property_id)
        print(property_record)
        if not property_record.exists():
            return {
                'error': 'Property not found'
            }
        try:
            update_data = {}
            for field in ['name', 'address', 'price', 'description', 'bedrooms', 'bathrooms', 'area', 'garden', 'state']:
                if field in kwargs:
                    update_data[field] = kwargs[field]
            property_record.write(update_data)
            return {
                'message': 'Property updated successfully',
                'property_id': property_record.id
            }
        except Exception as e:
            return {
                'error': e
            }

    @http.route('/api/v1/<int:property_id>', auth="none", methods=['DELETE'], csrf=False)
    def delete_property(self, property_id):
        #property_record = request.env['property'].sudo().browse(property_id)
        property_record = request.env['property'].sudo().search([('id', '=', property_id)])
        if not property_record.exists():
            return http.request.make_json_response({
                'error': 'Property not found'
            })
        try:
            property_record.unlink()
            return http.request.make_json_response({
                'message': 'Property deleted successfully'
            })
        except Exception as e:
            return http.request.make_json_response({
                'error': e
            }, status=500)