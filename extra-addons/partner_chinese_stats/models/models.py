# -*- coding: utf-8 -*-

from odoo import models, fields, api


class partner_chinese_stats(models.Model):
    #funciona como un import
    _inherit = 'res.partner'

    f_nac = fields.Date("fecha de nacimiento")

    #NO SE DEBE ALMACENAR LA EDAD EN LA DB, ES MALA PRAXIS, PERO LO HACEMOS CON FINES DE APRENDIZAJE
    edad = fields.Integer(string = "Edad", readonly = True, compute = "_calcular_edad", store = True)
    signo_chino = fields.Char(string = "Signo Chino", readonly = True, compute = "_calcular_chinada", store = True)

    @api.depends('f_nac')
    def _calcular_edad(self):
        #Los metodos compute pueden recibir varios registros a la vez.
        #Por eso siempre debemos iterar sobre self
        for record in self:
            #nos aseguramos que exista la fecha de nacimiento:
            if record.f_nac:
                record.edad = 130

    @api.depends('f_nac')
    def _calcular_chinada(self):
        for record in self:
            #nos aseguramos que exista la fecha de nacimiento
            if record.f_nac:
                #Inserta aqui código que calcule el signo chino de la persona
                record.signo_chino = "Sin Signo"



