from odoo import _, api, fields, models

# class PosOrder(models.Model):
#     _inherit="pos.order"

#     est_time=fields.Integer()


# class PosSession(models.Model):
#     _inherit="pos.load.mixin"

    # def _loader_params_product_product(self):
    #     result=super()._loader_params_product_product()
    #     result['search_params']['fields'].append('chef_id')
    #     return result


    # def _load_pos_data_fields(self, config_id):
    #     res = super()._load_pos_data_fields(config_id)
    #     res.append('chef_id')
    #     return res


class ProductProduct(models.Model):
    _inherit='product.product'


    @api.model
    def _load_pos_data_fields(self, config_id):
        res = super()._load_pos_data_fields(config_id)
        res+=['chef_id','prep_time']
        return res

        