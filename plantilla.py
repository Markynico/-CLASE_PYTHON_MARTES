import time #esta libreria la importamos para usar time.sleep(1) que nos permite pausar la ejecucion 1 segundo

print("Hola chicos, vamos a usar este archivo para trabajar en conjunto")
print("Haremos un ejercicio que pueda ser dividido en funciones, para que cada uno pueda trabajar en la funcion que le toque :)")
print("La consigna es terminar el programa que permite manejar una base de datos, dicha lista solo contiene nombres")



#------ESPACIO DE TRABAJO PARA LAS FUNCIONES -----------

#les dejo las definiciones listas para que ustedes las completen

def agregar_usuario():
    #aqui va la logica de agregar un usuario
    #recordatorio: pedimos datos con input() y agregamos con .append()
    pass


def buscar_usuario(nombre_a_buscar):
    # Revisar si 'nombre_a_buscar' esta en lista_usuarios.
    # mostrar con print si se encontró o no.
    for i in lista_usuarios:
        if i == nombre_a_buscar:
            usuario_encontrado = True
            break
        else:
            usuario_encontrado = False
    if usuario_encontrado == True:
        print("El usuario ha sido encontrado en la lista\n")
    else:
        print("El usuario no ha sido encontrado en la lista\n")
    pass


def eliminar_usuario(nombre_a_eliminar):
    # Revisar si 'nombre_a_eliminar' esta en la lista
    # Si está, borrarlo con .remove(). Si no, avisar que no existe
    pass

#- aqui va la funcion de mostrar lista

#---------- FIN ESPACIO DE FUNCIONES ----------------


#Les dejo ya listo un poco del codigo avanzado para que nos sirva de plantilla
#LISTA INICIALIZADA:
lista_usuarios = [] #empieza vacia y recordemos que la vamos a llenar con nombres (strings)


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
            persona_a_buscar = input("Ingrese el nombre a eliminar: ")
            print("AQUI VA LA FUNCION DE eliminar un usuario")
            #lo mismo que en el caso 2, la funcion recibe un parametro "persona_a_buscar" y deberemos revisar si el nombre existe en la lista
            eliminar_usuario(persona_a_buscar)
        case 4:
            print("AQUI VA LA FUNCION DE mostrar listado de usuarios")
            #la usaremos asi: mostrar_lista() y se mostrara con print el listado completo
        case 5:
            print("- SALIENDO...")


time.sleep(1)
print("Gracias por usar el programa!")