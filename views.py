'''
Objeto HttpResponse ---> Envia respuestas al cliente
Objeto HttpRequest ---> Recibir peticiones del cliente
python manage.py runserver
'''

from django.http import HttpResponse
from .services import calcular_suma, calcular_imc, status_imc, datos_sexo, datos_turno

def inicio (resquest): 
    html: str = '''
        <!DOCTYPE html>
        <html lang="es">
            <head>
                <title>Página de inicio</title>
            </head>
            <body>
                <h1>Bienvenido a mi página de inicio</h1>
            </body>
            <footer></footer>
        </html>
    '''

    return HttpResponse(html)

def contacto(request):
    html: str = '''
        <!DOCTYPE html>
        <html lang="es">
            <head>
                <title>Página de Contactos</title>
            </head>
            <body>
                <h1>Bienvenido a mi página de contacto</h1>
            </body>
            <footer></footer>
        </html>
    '''

    return HttpResponse(html)

def sumar(request,nro_uno,nro_dos):
    suma: int = calcular_suma(nro_uno, nro_dos)
    html: str = f'''
        <!DOCTYPE html>
        <html lang="es">
            <head>
                <title>Página de Sumar</title>
            </head>
            <body>
                <h1>El resultado de la suma es {suma}</h1>
            </body>
            <footer></footer>
        </html>
    '''

    return HttpResponse(html)

def imc(request,peso,altura):
    imc: float = calcular_imc(float(peso), float(altura))
    status: str = status_imc(imc).upper()
    html: str = f'''
        <!DOCTYPE html>
        <html lang="es">
            <head>
                <title>Página de IMC</title>
            </head>
            <body>
                <h1>El resultado de la IMC es {imc:.2f} ({status})</h1>
            </body>
            <footer></footer>
        </html>
    '''

    return HttpResponse(html)

def registro(request):
    #definir variables
    cedula: str = '24.122.479'
    nombre: str = 'martha'
    apellido: str = 'lopez'
    edad: int = '25'
    altura: float = '1.69'
    sexo: bool = True  # True = femenino, False = masculino 
    turno: int = 1  # 1 = mañana, 2 = tarde, 3 = noche 
    datos_s: str = datos_sexo(sexo)
    datos_t: str = datos_turno(turno)
    html: str = f'''
        <!DOCTYPE html>
        <html lang="es">
            <head>
                <title>registro de Alumnos</title>
            </head>
            <body>
                <h1>Datos del alumno</h1>
                <h3>Cedula: {cedula}</h3>
                <h3>Nombre completo: {nombre.upper()} {apellido.upper()}</h3>
                <h3>Edad: {edad}</h3>
                <h3>Altura: {altura}</h3>
                <h3>Sexo: {datos_s}</h3>
                <h3>Turno: {datos_t}</h3>
            </body>
            <footer></footer>
        </html>
    '''
    return HttpResponse(html)