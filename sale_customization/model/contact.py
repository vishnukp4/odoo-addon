from odoo import api,fields,models



class ContactCustomer(models.Model):
        _inherit='res.partner'


        block_customer=fields.Boolean(string="Block Customer")



        
          
           