from odoo import api,fields,models


class ProductTemplate(models.Model):
    _inherit='product.template'

    category=fields.Selection([('starters','Starters'),('main_course','Main Course'),('rice','Rice'),('bread','Bread'),('desserts','Desserts'),('beverages','Beverages'),('disposables','Disposables'),('special_services','Special Services'),],string="Category Types")
    item_type=fields.Selection([('veg','Veg'),('non_veg','Non Veg'),('beverage','Beverage'),('disposable','Disposable'),('service','Service'),],string="Item Types")
    is_buffet=fields.Boolean(string="Is Buffet Item")
    track_delivery=fields.Boolean(string="Track Delivery")
    chef=fields.Selection([('chef1','Chef 1'),('chef2','Chef 2'),('chef3','Chef 3'),('chef4','Chef 4')],string="Chef")
    prep_time=fields.Integer(string="Preparation Time")
    cheff=fields.Many2many('res.users',string="Chef")
    chef_id=fields.Many2one('res.users',string="Chef")


    # @api.model
    # def _load_pos_data_fields(self, config_id):
    #     res = super()._load_pos_data_fields(config_id)
    #     res+=['chef_id']
    #     return res

