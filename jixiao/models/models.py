from odoo import models, fields, api


#考核标准表
class Kaohebiaozhun(models.Model):
    _name = 'jixiao.kaohebioazhun'
    _description = '考核标准表'

    name = fields.Char(string='考核名称')
    fenlei = fields.Selection(selection=[('1', '分类一'), ('2', '分类二')], string='分类')
    department = fields.Many2one('hr.department', string='提供单位')
    score = fields.Float(string='考核分值')

class jixiao(models.Model):
    _name = 'jixiao.jixiao'
    _description = '绩效考核数据表'

    name = fields.Char(string='被考核事项')
    bei_department = fields.Many2one('hr.department', string='被考核单位')
    kao_department = fields.Many2one('hr.department', string='考核单位')
    kaohebiaozhun = fields.Many2one('jixiao.kaohebioazhun', string='考核标准')
    score = fields.Float(string='考核分值', related = 'kaohebiaozhun.score', store= True)
    date=fields.Date(string='考核日期')
    description = fields.Html(string="描述")


