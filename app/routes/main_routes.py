from flask import Blueprint, render_template, session, request, redirect, url_for, flash
#los dos puntos son para subir un directorio arriba, se agregan los nombres de la tabla
from ..models import Usuario, Vacante
#Blueprint se importa de flask sirve para ordenar las rutas, debajo de ese codigo, se accedera a main
# main_bp es una variable que se realizo 
main_bp = Blueprint('main', __name__)
#decorador de una funcion que nos permite vinvular la ruta 
@main_bp.route('/')
def index():
    #mostrara las ultimas vacantes
    #la variable vacantes guardara la busqueda, desc es para ordenar de manera descendiente y limitado a tres
    vacantes = Vacante.query.order_by(Vacante.fecha_publicacion.desc()).limit(3).all()
    return render_template ('index.html', vacantes=vacantes)


@main_bp.route('/acerca')
def acerca():
    return render_template ('acerca.html')