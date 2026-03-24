from odoo import api,fields,models
from odoo.exceptions import ValidationError 

class DeliveryDetails(models.Model):
    _name='delivery.details'
    _description='delivery details'
    _rec_name='vechicle_name'

    vechicle_name=fields.Char(string='Vechicle Name',required=True)
    is_available=fields.Boolean(string='Is Available')
    driver_name=fields.Char(string='Driver Name',required=True)
    driver_phone=fields.Char(string='Driver PhoneNumber',required=True)

    @api.constrains('driver_phone')
    def _phone(self):
        for i in self:
            if len(i.driver_phone) !=10:
                    raise ValidationError("Enter Valid Number")

