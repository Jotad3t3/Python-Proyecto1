def mostrar_titulo():
    print("=== CONSULTA COVID-19 COLOMBIA ===\n")


def pedir_datos():
    departamento = input("Ingrese el nombre del departamento: ")

    try:
        limite = int(input("Ingrese el número de registros a consultar: "))
    except ValueError:
        print("Debe ingresar un número válido.")
        return None, None

    return departamento, limite


def mostrar_resultados(df):
    if df.empty:
        print("No se encontraron resultados.")
    else:
        print("\n=== RESULTADOS ===\n")
        print(df.to_string(index=False))

def preguntar_continuar():
    opcion = input("\n¿Desea realizar otra búsqueda? (s/n): ").lower()
    return opcion == "s"