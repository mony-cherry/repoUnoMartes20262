#funciones para crear un grupo

def registrar_grupo(nombre_grupo, numero_integrantes):
    integrantes=[]
    print(f"grupo creado: {numero_integrantes}")
    for _ in range(numero_integrantes): 
        integrante={
            "nombre": input("digita tu nombre: "),
            "correo": input("digita tu correo: "),
            "contraseña": input("digita tu contraseña: ")
         }
        integrantes.append(integrante)
    return integrantes

#funcion para evaluar un grupo
def evaluar_grupo(integrtantes,notas_eficiencia,notas_efectividad,notas_calidad,notas_modelo):
    promedio_eficiencia=sum(notas_eficiencia)/len(notas_eficiencia)
    promedio_efectividad=sum(notas_efectividad)/len(notas_efectividad)
    promedio_calidad=sum(notas_calidad)/len(notas_calidad)
    promedio_modelo=sum(notas_modelo)/len(notas_modelo)
    promedio_total=(promedio_eficiencia+promedio_efectividad+promedio_calidad+promedio_modelo)/4
    return promedio_total
