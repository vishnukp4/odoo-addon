from odoo import api,fields,models


class QuotationTemplatelines(models.Model):
    _name="quotation.template.lines"
    _rec_name='template_id'


    template_id=fields.Many2one('quotation.template')
    product_id=fields.Many2one('product.template',domain=[('categ_id.name', '=', 'Catering Services')])
    guest_qty=fields.Integer(string='Guest Quantity')   
    unit_qty=fields.Float(string='Unit Quantity')
    price=fields.Float(string='Price',related='product_id.list_price')
    subtotal=fields.Float(string='SubTotal',compute='_compute_subtotal',store=True)
    buffet=fields.Boolean(string='buffet',related='product_id.is_buffet')




    @api.depends('product_id.is_buffet','guest_qty','unit_qty','price')
    def _compute_subtotal(self):
              for i in self:
                    if i.product_id and i.product_id.is_buffet:
                           i.subtotal=i.price*i.guest_qty
                    else:
                           i.subtotal=i.price*i.unit_qty