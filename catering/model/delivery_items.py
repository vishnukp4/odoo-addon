from odoo import api,fields,models

class DeliveryItems(models.Model):
    _name='delivery.items'
    _rec_name='product_name'

    order_id=fields.Many2one('catering.orders')
    product_id=fields.Many2one('product.template',domain=[('categ_id.name', '=', 'Catering Services')])
    product_name=fields.Char(string='Product')
    delivered_qty=fields.Float(string='Delivered Quantity')
    returned_qty=fields.Float(string='Returned quantity')
    missing_qty=fields.Float(string='Missing Quantity',compute='_missing',store=True)

    @api.depends('delivered_qty','returned_qty')
    def _missing(self):
        for i in self:
          if i.returned_qty:
             if i.returned_qty<i.delivered_qty:
                i.missing_qty=i.delivered_qty-i.returned_qty
             
