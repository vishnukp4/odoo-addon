from odoo import api, fields, models
from odoo.exceptions import ValidationError
import json,io
import xlsxwriter
from odoo.tools import date_utils
from odoo.tools import json_default
from datetime import datetime,date

class CustomReport(models.TransientModel):
    _name = "custom.report"

    customer_id = fields.Many2many("res.partner", string="Customer", domain=[("customer_rank", ">", 0)])
    date_from = fields.Datetime(string="Date From")
    date_to = fields.Datetime(string="Date To")

    def custom_create(self):
            domain=[]
            if self.customer_id:
                domain.append(("customer_id", "=",self.customer_id.ids))
            if self.date_from:
                domain.append(("event_datetime", ">=",self.date_from))

            if self.date_to:
                domain.append(("event_datetime", "<=",self.date_to))
            orders=self.env["catering.orders"].search_read(domain,['customer_id','order_number','event_datetime','delivery_locaton','state'])
            data={
                 "order": orders,
                 "date_from":self.date_from,
                 "date_to": self.date_to,
                 "customer_id": self.customer_id.id
            }

            return self.env.ref("catering.custom_report").report_action(self,data=data)
    
    
    def print_xlsx(self):
         domain=[]
         if self.customer_id:
                domain.append(("customer_id", "=",self.customer_id.ids))
         if self.date_from:
                domain.append(("event_datetime", ">=",self.date_from))

         if self.date_to:
                domain.append(("event_datetime", "<=",self.date_to))
         orders=self.env["catering.orders"].search_read(domain,['customer_id','order_number','event_datetime','delivery_locaton','state'])
         
         data = {
            'date_from': self.date_from,
            'date_to': self.date_to,
            "customer_id": self.customer_id.id,
            'orders': orders
            }
               
         return {
           'type': 'ir.actions.report',
           'data': {'model': 'custom.report',
                    'options': json.dumps(data,default=json_default),
                    'output_format': 'xlsx',
                    'report_name': 'Excel Report',
                    },
           'report_type': 'xlsx',
       }
    
    def get_xlsx_report(self, data, response):
       from_date=data['date_from']
       to_date=data['date_to']
       customer=data['customer_id']

       output = io.BytesIO()
       workbook = xlsxwriter.Workbook(output, {'in_memory': True})
       sheet=workbook.add_worksheet('docs')
       head = workbook.add_format(
           {'align': 'center', 'bold': True, 'font_size': '20px'})
       heading = workbook.add_format(
           {'align': 'center', 'bold': True, 'font_size': '10px','border': 1})
       center = workbook.add_format(
           {'align': 'center','font_size': '11px','border': 1})
       sheet.merge_range('B2:F3', 'CATERING REPORT', head)
       sheet.set_column(1, 1, 20)
       sheet.set_column(2, 2, 20)
       sheet.set_column(3, 3, 20)

       if data['date_from'] and data['date_to']: 
            sheet.write(4,1,'From Date: ' + from_date)
            sheet.write(6,1,'To Date: ' + to_date)
       elif data['date_from']:
            sheet.write(4,1,'From Date: ' + from_date)
       elif data['date_to']:
            sheet.write(6,1,  customer)
    

       sheet.merge_range('A10:A11', 'Sl/No',heading)
       sheet.merge_range('B10:B11', 'Order Number',heading)
       sheet.merge_range('C10:C11', 'Customer',heading)
       sheet.merge_range('D10:E11', 'Event Date',heading)
       sheet.merge_range('F10:G11', 'State',heading)


       row=11
       num=1
       for line in data['orders']:
            sheet.write(row,1,line.get('order_number'),center)

            if line.get('customer_id'):
                sheet.write(row,2,line.get('customer_id')[1],center)

            if line.get('event_datetime'):
                sheet.merge_range(f'D{row+1}:E{row+1}',line.get('event_datetime'),center)
            else:
                sheet.merge_range(f'D{row+1}:E{row+1}','N/A',center)

            if line.get('state')=='ready_to_dispatch':
                sheet.merge_range(f'F{row+1}:G{row+1}','ready to dispatch',center)
            else:
                sheet.merge_range(f'F{row+1}:G{row+1}',line.get('state'),center)

            sheet.write(row,0,num,center)
            row += 1
            num += 1


       workbook.close()
       output.seek(0)
       response.stream.write(output.read())
       output.close()




    