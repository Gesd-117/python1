import math

def calcular_suma(nro_uno: int, nro_dos: int) -> int :
    return nro_uno + nro_dos

def calcular_imc(peso: float, altura: float) -> float:
    return peso / (math.pow(altura,2))

def status_imc(imc: float) -> str:
    if imc < 18.5:
        return 'bajo peso'
    elif imc >= 18.5 and imc < 24.99:
        return 'peso normal'
    elif imc >= 24.99 and imc < 29.99:
        return 'sobrepeso'
    else:
        return 'obesidad'
    
def datos_sexo(sexo: bool) -> str:
    if sexo == True:
        return 'Femenino'
    else:
        return 'Masculino'
    

def datos_turno(turno: int) -> str:
    match turno:
        case 1: return 'Mañana'
        case 2: return 'Tarde'
        case 3: return 'Noche'
        case _: return 'Sin turno'