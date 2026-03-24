from odoo import api,models,fields


class StockMove(models.Model):
    _inherit='stock.move'

    order_id=fields.Many2one('catering.orders',string="Order Name")
    returned_qty=fields.Float(string='Returned quantity')
    missing_qty=fields.Float(string='Missing Quantity',compute='_missing',store=True)


    @api.depends('product_uom_qty','returned_qty')
    def _missing(self):
        for i in self:
          if i.returned_qty:
             if i.returned_qty<i.product_uom_qty:
                i.missing_qty=i.product_uom_qty-i.returned_qty
             

# access_delivery_group,delivery,model_catering_orders,group_delivery,1,1,0,0


# access_sales,access.sales,model_catering_orders,catering_group_sales,1,1,1,0
# access_kitchen,access.kitchen,model_catering_orders,catering_group_kitchen,1,1,0,0
# access_delivery,access.delivery,model_catering_orders,catering_group_delivery,1,1,0,0
# access_manager,access.manager,model_catering_orders,catering_group_manager,1,1,1,1