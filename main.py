from api.consultas import consultar_casos
from ui.interfaz import (
    mostrar_titulo,
    pedir_datos,
    mostrar_resultados,
    preguntar_continuar
)


def main():
    mostrar_titulo()

    while True:
        departamento, limite = pedir_datos()

        if departamento is None:
            continue

        df = consultar_casos(departamento, limite)
        mostrar_resultados(df)

        if not preguntar_continuar():
            print("\nPrograma finalizado.")
            break


if __name__ == "__main__":
    main()