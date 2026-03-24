from odoo import models, fields,api

class EstateProperty(models.Model):
    _name = 'estate.property'
    
    name = fields.Char(string='Title')
    description = fields.Text(string='Description')
    bedrooms = fields.Integer(string='Bedrooms')

    state = fields.Selection(
    [   ('available','Available'),
        ('reserved','Reserved'),
        ('sold','Sold'),
    ],

        string="Status",
    )
    property_type_id=fields.Many2one('estate.property.type',string='Type')
    tag_ids=fields.Many2many('estate.property.tags')
    offer_id=fields.One2many('estate.property.offers','property_id')
    living_area=fields.Float(string='Living Area')
    garden_area=fields.Float(string='Garden Area')
    total_area=fields.Float(string='Total Area',compute="_compute_total_area")

    api.depends('living_area','garden_area')
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area



class EstatePropertyType(models.Model):
    _name='estate.property.type'

    name=fields.Char(string='Propertys Types')
    property_ids=fields.One2many('estate.property','property_type_id',string='Properties')



class EstatePropertyTags(models.Model):
    _name='estate.property.tags'

    name=fields.Char(string='Propertys Tags')


class EstatePropertyOffers(models.Model):
    _name='estate.property.offers'

    property_id = fields.Many2one('estate.property',string="Property")

    partner_id = fields.Many2one('res.partner', string="Customer")   

    price=fields.Float(string='Offer Price')




