from odoo import http
from odoo.addons.portal.controllers.portal import CustomerPortal,pager
from odoo.http import request
from odoo import tools,api, fields, models
from datetime import datetime

class CustomCateringPortal(CustomerPortal):
    def _prepare_home_portal_values(self,counters):
        values=super()._prepare_home_portal_values(counters)
        if 'portal_catering_count' in counters:
            values['portal_catering_count'] = request.env['catering.orders'].sudo().search_count([])
        return values

    @http.route(['/my/catering','/my/catering/page/<int:page>'], type='http', auth="user", website=True)
    def portal_my_catering_list(self,page=1):
        values = self._prepare_portal_layout_values()
        domain=('create_uid', '=', request.env.user.id)
        total=request.env['catering.orders'].search_count([(domain)]) 
        page_detail=pager(url='/my/catering',total=total,page=page,step=10)
        orders = request.env['catering.orders'].search([('create_uid', '=', request.env.user.id,)],limit=10,offset=page_detail['offset']) 
        values.update({'orders': orders,'page_name': 'catering','pager':page_detail})
        return request.render("catering.portal_catering_list_view", values)
    
    @http.route(['/my/catering/<int:order_id>'], type='http', auth="user", website=True)
    def portal_my_custom_order_form(self, order_id):
        order = request.env['catering.orders'].browse(order_id)
        if not order:
            return request.redirect('/my/catering')
        values = {'order': order, 'page_name': 'catering_order_form'}
        return request.render("catering.portal_my_custom_order_form", values)


    @http.route(['/my/catering/create'], type='http', auth="user", website=True)
    def portal_custom_order(self):
        order=request.env.user.partner_id
        prod=request.env['quotation.template'].search([])
        product={'product':prod,'order':order, 'page_name': 'catering_order_create'}
        return request.render("catering.portal_custom_form",product)
    
    
    @http.route(['/my/catering/new'], type='http', auth="user", website=True,)
    def portal_custom_new_order(self,**post):
        partner=request.env.user.partner_id.id
        datet=post.get('event_datetime')
        datett=datetime.strptime(datet,'%Y-%m-%dT%H:%M')
        request.env['catering.orders'].sudo().create({'customer_id':partner,'delivery_locaton':post.get('delivery_locaton'),'event_datetime':datett,'order_type':post.get('order_type'),'state': 'draft','template_id':post.get('template_id')})
        return request.redirect("/my/catering")





