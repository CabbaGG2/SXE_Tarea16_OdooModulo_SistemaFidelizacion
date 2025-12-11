# -*- coding: utf-8 -*-
from datetime import date

from dateutil.utils import today
from odoo import models, fields, api


class partner_chinese_stats(models.Model):
    #funciona como un import
    _inherit = 'res.partner'

    f_nac = fields.Date("fecha de nacimiento")

    #NO SE DEBE ALMACENAR LA EDAD EN LA DB, ES MALA PRAXIS, PERO LO HACEMOS CON FINES DE APRENDIZAJE
    edad = fields.Integer(string = "Edad", readonly = True, compute = "_calcular_edad", store = True)
    signo_chino = fields.Char(string = "Signo Chino", readonly = True, compute = "_calcular_chinada", store = True)

    #Variables para la actividad de fidelizacion
    codigo_socio = fields.Char(string = "Codigo de Socio", help = "VIP-1234")
    nivel_fidelidad = fields.Char(string="Nivel de Fidelidad", readonly=True, compute= "_calcular_fidelidad", store=True)

    @api.depends('f_nac')
    def _calcular_edad(self):
        hoy = date.today()
        #Los metodos compute pueden recibir varios registros a la vez.
        #Por eso siempre debemos iterar sobre self
        for record in self:
            #nos aseguramos que exista la fecha de nacimiento:
            if record.f_nac:
                #Hay que convertir la fecha a objeto Date
                fecha = fields.Date.from_string(record.f_nac)

                age = hoy.year - fecha.year - ((hoy.month, hoy.day) < (fecha.month, fecha.day))
                record.edad = age
            else:
                record.edad = 0

    @api.depends('f_nac')
    def _calcular_chinada(self):
        #creamos una colección en orden de los animales del zodiaco
        signos = ["Rata", "Buey", "Tigre", "Conejo", "Dragón", "Serpiente", "Caballo", "Cabra", "Mono", "Gallo", "Perro", "Cerdo"]

        for record in self:
            #nos aseguramos que exista la fecha de nacimiento
            if record.f_nac:
                #Inserta aqui código que calcule el signo chino de la persona
                #convertimos a objeto Date
                fecha = fields.Date.from_string(record.f_nac)
                resta_anos = fecha.year - 1900
                indice = resta_anos % 12
                record.signo_chino = signos[indice]
            else:
                record.signo_chino = "No se ha asignado fecha de nacimiento"


    #metodo para calcular el nivel de fidelidad del contacto
    @api.depends('codigo_socio')
    def _calcular_fidelidad(self):
        for record in self:

            #creamos una variable para no repetir record.codigo_socio como un loro
            codigo = record.codigo_socio

            if codigo and codigo.upper().startswith('G'):
                record.nivel_fidelidad = "Gold"

            elif codigo:
                record.nivel_fidelidad = "Premium"

            else:
                record.nivel_fidelidad = "Estandar"
