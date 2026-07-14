import time #esta libreria la importamos para usar time.sleep(1) que nos permite pausar la ejecucion 1 segundo

print("Hola chicos, vamos a usar este archivo para trabajar en conjunto")
print("Haremos un ejercicio que pueda ser dividido en funciones, para que cada uno pueda trabajar en la funcion que le toque :)")
print("La consigna es terminar el programa que permite manejar una base de datos, dicha lista solo contiene nombres")



#------ESPACIO DE TRABAJO PARA LAS FUNCIONES -----------

#les dejo las definiciones listas para que ustedes las completen

def agregar_usuario():
    print("Deseas crear un usuario?")
    seleccion = int(input("1 :si  2:no  "))

    if seleccion == 1:
        nombre = input(" Ingrese su usuario: ")
    else:
        print("Cancelando operacion...")

    lista_usuarios.append(nombre) #MUY BIEN 
    print(f"Usuarios creados {nombre}")


def buscar_usuario(nombre_a_buscar):
    # Revisar si 'nombre_a_buscar' esta en lista_usuarios.
    # mostrar con print si se encontró o no.
    pass


def eliminar_usuario(nombre_a_eliminar):
    for variable_nombre in lista_usuarios:
        if variable_nombre == nombre_a_eliminar:
            persona_encontrada_eliminar = True
            break
        else:
            persona_encontrada_eliminar = False
        #aqui ya sabemos si encontramos o no al usuario
    if persona_encontrada_eliminar == True:
        print("usuario eliminado con exito")
        lista_usuarios.remove(nombre_a_eliminar)
    else:
        print("NO SE ENCONTRO A LA PERSONA")
            

#- aqui va la funcion de mostrar lista

#---------- FIN ESPACIO DE FUNCIONES ----------------


#Les dejo ya listo un poco del codigo avanzado para que nos sirva de plantilla
#LISTA INICIALIZADA:
lista_usuarios = ["marcos", "damian", "alessandro"] #empieza vacia y recordemos que la vamos a llenar con nombres (strings)


opcion = 0 #inicializo la opcion en cero
while opcion != 5:
    print("--- MENU DE OPCIONES ---")
    print(" 1 INGRESAR USUARIO")
    print(" 2 BUSCAR USUARIO")
    print(" 3 ELIMINAR USUARIO")
    print(" 4 MOSTRAR LISTADO DE USUARIOS")
    print(" 5 SALIR")
    opcion = int(input(" Ingrese su opcion : "))

    match opcion:
        case 1:
            #print("AQUI VA LA FUNCION DE INGRESAR UN USUARIO")
            agregar_usuario()
        case 2:
            persona_a_buscar = input("Ingrese el nombre a buscar en la lista: ")
            #print("AQUI VA LA FUNCION DE BUSCAR UN USUARIO")
            #en este caso la funcion la vamos a utilizar con un PARAMETRO, para que solamente tenga que buscar en la lista sin pedir inputs
            buscar_usuario(persona_a_buscar)
        case 3:
            #aqui pedimos el nombre
            persona_a_eliminar = input("Que usuario desea eliminar ")
            # #lo mismo que en el caso 2, la funcion recibe un parametro "persona_a_buscar" y deberemos revisar si el nombre existe en la lista
            eliminar_usuario(persona_a_eliminar)
        case 4:
            print("lista de usuarios vale: ", lista_usuarios)
        case 5:
            print("- SALIENDO...")


time.sleep(1)
print("Gracias por usar el programa!")