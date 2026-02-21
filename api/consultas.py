import pandas as pd
from sodapy import Socrata


def consultar_casos(departamento, limite):
    client = Socrata("www.datos.gov.co", None)

    results = client.get(
        "gt2j-8ykr",
        where=f"departamento_nom='{departamento.upper()}'",
        limit=limite
    )

    df = pd.DataFrame.from_records(results)

    columnas_requeridas = [
        "ciudad_municipio_nom",
        "departamento_nom",
        "edad",
        "tipo",
        "estado",
        "pais_viajo_1_nom"
    ]

    columnas_existentes = [col for col in columnas_requeridas if col in df.columns]

    return df[columnas_existentes]