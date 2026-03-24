from odoo import models, fields,api
from odoo.exceptions import ValidationError


class SalesOrder(models.Model):
    _inherit='sale.order'

    phone_number=fields.Char(string="Phone Number",related='partner_id.phone')
    order_date=fields.Datetime(string="Order Date")
    repeat_customer=fields.Boolean(string="Repeat Customer")
    total_quantity=fields.Float(string="Total Quantity")
    sales_count=fields.Integer(compute='_sales_count')




    def _sales_count(self):
          for record in self:
                record.sales_count=self.env['sale.order'].search_count([('partner_id', '=',self.partner_id.id),('state','=','sale')])
          
          
    def action_confirm(self):
           if self.date_order and self.date_order < fields.Datetime.today():
                  raise ValidationError("Choose A Valid Date")
           
           sale=self.env['sale.order'].search([('partner_id', '=',self.partner_id.id),('state', '=','sale')])
           if sale:
                  self.repeat_customer=True

           if self.partner_id.block_customer == True:
                  raise ValidationError("The customer has been blocked")
           return super().action_confirm()
           

    @api.onchange('order_line')
    def total(self):
          total=0
          for i in self.order_line:
                total+=i.product_uom_qty
          self.total_quantity=total

                
                
                 
    def smartbutton(self):
       self.ensure_one()
       return{
            'type': 'ir.actions.act_window',
            'name': 'Saleconfirm',
            'view_mode': 'list,form',
            'res_model': 'sale.order',
            'domain': [('partner_id', '=',self.partner_id.id),('state', '=','sale')],
            'context': "{'create': False}"
          
        }
           

    
           



