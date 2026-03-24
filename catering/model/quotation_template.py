from odoo import api,fields,models


class QuotationTemplate(models.Model):
    _name="quotation.template"
    _rec_name='template_name'
    _inherit=['mail.thread','mail.activity.mixin']




    template_name=fields.Char(string="Template Name ")
    event_type=fields.Selection([('buffet','Buffet'),('platter','Platter'),('individual_boxes','Individual Boxes'),('corporate_catering','Corporate Catering'),],string="Event Types")
    template_line_ids=fields.One2many('quotation.template.lines','template_id')