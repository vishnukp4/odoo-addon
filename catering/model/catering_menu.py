from odoo import api,fields,models
from odoo.exceptions import ValidationError


class CateringMenuItem(models.Model):
       _name='catering.menuitem'
       _description='catering menuitem'
       _rec_name='item_name'
       _inherit=['mail.thread','mail.activity.mixin']


       item_name=fields.Many2one('product.template',string='Item Name',domain=[('categ_id.name', '=', 'Catering Services')])
       category=fields.Selection([('starters','Starters'),('main_course','Main Course'),('rice','Rice'),('bread','Bread'),('desserts','Desserts'),('beverages','Beverages'),('disposables','Disposables'),('special_services','Special Services'),])
       price=fields.Float(string='Price',related='item_name.list_price')
       item_type=fields.Selection([('veg','Veg'),('non_veg','Non Veg'),('beverage','Beverage'),('disposable','Disposable'),('service','Service'),])
       is_buffet=fields.Boolean(string="Is Buffet Item")
       track_delivery=fields.Boolean(string='Track Delivery')


class CateringOrderLines(models.Model):
       _name='catering.order.lines'
       _description='catering order lines'
   
       order_id=fields.Many2one('catering.orders',ondelete='cascade')
       menu_item_id=fields.Many2one('catering.menuitem')
       product_id=fields.Many2one('product.template',domain=[('categ_id.name', '=', 'Catering Services')],required=True)
       guest_qty=fields.Integer(string='Guest Quantity')   
       unit_qty=fields.Float(string='Unit Quantity')
       price=fields.Float(string='Price',related='product_id.list_price')
       subtotal=fields.Float(string='SubTotal',compute='_compute_subtotal',store=True)
       buffet=fields.Boolean(string='buffet',related='product_id.is_buffet')

       @api.depends('product_id','guest_qty','unit_qty','price')
       def _compute_subtotal(self):
              for i in self:
                    if i.product_id and i.product_id.is_buffet:
                           i.subtotal=i.price*i.guest_qty
                    else:
                           i.subtotal=i.price*i.unit_qty

       # @api.constrains('product_id')
       # def _qty(self):
       #        for i in self:
       #               if i.product_id.is_buffet and i.guest_qty==0:
       #                      raise ValidationError("Select Guest Quantity")
                     
       #               if not i.product_id.is_buffet and i.unit_qty==0:
       #                      raise ValidationError("Select Unit Quantity")
                     
       #               if i.unit_qty and i.guest_qty:
       #                      raise ValidationError("Only Select One Quantity")
                     

