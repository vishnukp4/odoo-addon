from odoo import api,fields,models
from odoo.exceptions import ValidationError,UserError
from datetime import timedelta,date,datetime


class CateringOrders(models.Model):
    _name='catering.orders'
    _description='catering orders'
    _rec_name='customer_id'
    _inherit=['mail.thread','mail.activity.mixin','portal.mixin']

    order_number=fields.Char(string='Order Number',default='New',readonly=True,Tracking=True)
    customer_id = fields.Many2one('res.partner',string="Customer",domain=[('customer_rank', '>', 0)])
    invoice_id=fields.Many2one('account.move',string="Invoice",readonly=True)
    credit_note_id=fields.Many2one('account.move',string="Credit Note")
    address=fields.Text(string="Address",store=True,readonly=True,compute="_compute_address",Tracking=True)
    email=fields.Char(string="Email",store=True,readonly=True,related='customer_id.email')
    phone=fields.Char(string="phone",store=True,readonly=True,related='customer_id.phone')
    street=fields.Char(string="Street",related='customer_id.street',store=True,Tracking=True)
    street2=fields.Char(string="Street",related='customer_id.street2',store=True,Tracking=True)
    zip=fields.Char(string="Zip",related='customer_id.zip',Tracking=True)
    city=fields.Char(string="City",related='customer_id.city',Tracking=True)
    country_id = fields.Many2one('res.country',related="customer_id.country_id",string="Country",Tracking=True)
    delivery_locaton=fields.Text(string="Delivery Location")
    event_datetime=fields.Datetime(string="Event Date & Delivery Time",Tracking=True)
    order_type=fields.Selection([('buffet','Buffet'),('platter','Platter'),('individual_boxes','Individual Boxes'),('corporate_catering','Corporate Catering'),],string="Order Types")
    state=fields.Selection([('draft','Draft'),('confirmed','Confirmed'),('ready_to_dispatch','Ready To Dispatch'),('delivered','Delivered'),('served','Served'),('completed','Completed'),('canceled','Canceled'),('invoiced','Invoiced')],default='draft')
    order_line_id=fields.One2many('catering.order.lines','order_id')
    vechicle_name=fields.Many2one('delivery.details',domain=[('is_available', '=', True)],string='Vechicle Name')
    driver_name=fields.Char(string='Driver Name',related='vechicle_name.driver_name')
    driver_phone=fields.Char(string='Driver Phone',related='vechicle_name.driver_phone')
    deliver_line_ids=fields.One2many('delivery.items','order_id')  
    invoice_count = fields.Integer(compute='invoice',default=0)
    template_id=fields.Many2one('quotation.template',string="Quotation Template")  
    stock_move_ids=fields.One2many('stock.move','order_id')  
    picking_id = fields.Many2one('stock.picking', string="Delivery")



    @api.model
    def email_auto(self):
                today=date.today()
                template=self.env.ref('catering.email_template_order_confirm')
                customer=self.search([('event_datetime','>=',today),('event_datetime','<' ,today + timedelta(days=1)),('state','=','confirmed')])
                for i in customer:
                        template.send_mail(i.id,force_send=True)

    @api.model
    def email_auto_rem(self):
                today=datetime.today()
                activity=self.search([('event_datetime','>=',today),('event_datetime','<' ,today + timedelta(hours=2)),('state','=','confirmed')])
                for i in activity:
                        i.activity_schedule('mail.mail_activity_data_todo',summary='Catering Delivery Preperation')


    @api.depends("street","street2","zip","city","country_id")
    def _compute_address(self):
           for i in self:
                add=[]
                if i.street:
                        add.append(i.street)
                if i.street2:
                        add.append(i.street2)
                if i.zip:
                        add.append(i.zip)
                if i.city:
                        add.append(i.city)
                if i.country_id:
                        add.append(i.country_id.name)
                        i.address=",".join(add)

    @api.model_create_multi
    def create(self,vals_list):
          for i in vals_list:
                if i.get('order_number','New')=='New':
                      code=self.env['ir.sequence'].next_by_code('catering.data')
                      i['order_number']=code
          res=super().create(vals_list)
          return res


    def button_done(self):
            self.state='confirmed'

    def button_cancel(self):
            self.state='canceled'

    def button_prep(self):
            self.state='ready_to_dispatch'

    def button_patch(self):
         if not self.picking_id:
            picking=self.env['stock.picking'].create({'partner_id': self.customer_id.id,'picking_type_id': self.env.ref('stock.picking_type_out').id,'location_id': self.env.ref('stock.stock_location_stock').id,'location_dest_id': self.env.ref('stock.stock_location_customers').id,'origin': self.order_number,})
            for line in self.order_line_id:
                        if line.product_id.track_delivery:
                                self.env['stock.move'].create({'product_id': line.product_id.product_variant_id.id,'product_uom_qty': line.unit_qty, 'product_uom': line.product_id.uom_id.id,'location_id': picking.location_id.id,'location_dest_id': picking.location_dest_id.id,'picking_id': picking.id,})  
                                            
            self.picking_id=picking.id
            self.state='delivered'
            self._delivery_line()

            return {
            'type': 'ir.actions.act_window',
            'res_model': 'stock.picking',
            'view_mode': 'form',
            'res_id': picking.id,
        }
         
    def delivery_smart(self):
        self.ensure_one()
        return{
            'type': 'ir.actions.act_window',
            'name': 'Delivery',
            'view_mode': 'list,form',
            'res_model': 'stock.picking',
            'domain': [('id', '=',self.picking_id.id)], 
            'context': "{'create': False}"
          
        }
         

    def record_return(self):
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'stock.return.picking',
            'view_mode': 'form',
            'target': 'new',
            'context': {'active_id': self.picking_id.id, 'active_model': 'stock.picking'}
        }
         
#     def record_delivery(self):
#         note=[]
#         for move in self.picking_id.move_ids:
#             delivered=move.product_uom_qty
#             returned=sum(move.move_dest_ids.mapped('product_uom_qty'))
#             missing=delivered-returned

#             if missing > 0 and self.invoice_id:
#                 note.append((0,0,{'product_id':move.product_id.product_variant_id.id,'quantity':missing,'price_unit':move.product_id.list_price}))
#             else:
#                 self.env['catering.order.lines'].create({'order_id':self.id,'product_id':move.product_id.id,'unit_qty':missing,'price':move.product_id.list_price})
                      
#         if self.invoice_id and note:
#                 credit=self.env['account.move'].create({'move_type':'out_refund','partner_id': self.customer_id.id,'invoice_line_ids': note})
#                 self.credit_note_id=credit.id

    def credit_note(self):
        self.ensure_one()
        return{
            'type': 'ir.actions.act_window',
            'name': 'Credit',
            'view_mode': 'list,form',
            'res_model': 'account.move',
            'domain': [('id','=',self.credit_note_id.id)],
            'context': "{'create': False}"

        } 
               

    def button_deli(self):
            self.state='served'
    
    def button_serv(self):
            self.state='completed'
            
    def button_return(self):
            self.state='draft'


    @api.constrains('event_datetime')
    def _date(self):
           if self.event_datetime and self.event_datetime < fields.Datetime.today():
                  raise ValidationError("Choose A Valid Date")
           


    @api.onchange('order_line_id')
    def auto(self):
     for record in self:
        for line in record.order_line_id:
               if line.product_id.is_buffet:
                if not line.guest_qty:
                      line.guest_qty=1
                      line.unit_qty=0
               elif not line.unit_qty:
                      line.guest_qty=0
                      line.unit_qty=1


        
#     constraint_name= models.Constraint( 'CHECK(age > 0)', 'Age must be a positive number.')
#      part_id=self.env['catering.orders'].fields_get()

    

    def _delivery_line(self):
           for i in self:
                if not i.deliver_line_ids: 
                  for line in i.order_line_id: 
                        if line.product_id.track_delivery:
                               self.env['delivery.items'].create({'order_id':i.id,'product_id':line.product_id.id,'delivered_qty':line.unit_qty})

    def create_invoice(self):
           for order in self:
                  if not order.invoice_id:
                        if order.order_line_id:
                                invoice_lines=[]
                                for line in order.order_line_id:
                                       if line.product_id.is_buffet:
                                              quantity=line.guest_qty
                                       else:
                                              quantity=line.unit_qty
                                              
                                       invoice_lines.append((0,0,{'product_id':line.product_id.product_variant_id.id,'quantity':quantity,'price_unit':line.price}))

                                invoice = self.env['account.move'].create({'move_type': 'out_invoice','partner_id':order.customer_id.id,'invoice_line_ids':invoice_lines})
                                order.invoice_id=invoice.id 
                                order.state='invoiced'

                                return{
                                        'type':'ir.actions.act_window', 
                                        'name':'Invoices',
                                        'view_mode': 'form',
                                        'res_model': 'account.move',
                                        'res_id': invoice.id
                             }  
                           
    def load_temp(self):
        for order in self:
               if order.template_id:
                      order.order_line_id.unlink()
               for line in order.template_id.template_line_ids:
                      self.env['catering.order.lines'].create({'order_id':order.id,'product_id':line.product_id.id,'guest_qty':line.guest_qty,'unit_qty':line.unit_qty,'price':line.price,'subtotal':line.subtotal})


    def unlink_temp(self):
           for order in self:
               for line in order.template_id.template_line_ids:
                  for linee in order.order_line_id:
                        if linee.item_name==line.product_id:
                                linee.unlink()
                       
                
               
    def action_smart_invoice(self):
        self.ensure_one()
        return{
            'type': 'ir.actions.act_window',
            'name': 'Invoices',
            'view_mode': 'list,form',
            'res_model': 'account.move',
            'domain': [('id', '=',self.invoice_id.id)],
            'context': "{'create': False}"
        }
    
        
    def record_delivery(self):
           for order in self:
                if not order.credit_note_id and order.invoice_id:
                        note=[]
                        for line in order.deliver_line_ids:
                                        if line.missing_qty<=0:
                                                raise ValidationError("Missing quantity error")
                                        note.append((0,0,{'product_id':line.product_id.product_variant_id.id,'quantity':line.missing_qty,'price_unit':line.product_id.list_price}))
                        credit=self.env['account.move'].create(({'move_type': 'out_refund','partner_id':order.customer_id.id,'invoice_line_ids':note}))
                        order.credit_note_id=credit.id  
                else:
                     if not order.invoice_id:
                        for line in order.deliver_line_ids:
                                self.env['catering.order.lines'].create({'order_id':order.id,'product_id':line.product_id.id,'unit_qty':line.missing_qty,'price':line.product_id.list_price})

    def credit_note(self):
        self.ensure_one()
        return{
            'type': 'ir.actions.act_window',
            'name': 'Credit',
            'view_mode': 'list,form',
            'res_model': 'account.move',
            'domain': [('id','=',self.credit_note_id.id)],
            'context': "{'create': False}"

        }
                        

