import re

numeros_extenso = {
    "zero": 0, "um": 1, "uma": 1, "dois": 2, "duas": 2,
    "três": 3, "tres": 3, "quatro": 4, "cinco": 5,
    "seis": 6, "sete": 7, "oito": 8, "nove": 9,
    "dez": 10, "onze": 11, "doze": 12, "treze": 13,
    "quatorze": 14, "quinze": 15, "dezesseis": 16,
    "dezessete": 17, "dezoito": 18, "dezenove": 19,
    "vinte": 20, "trinta": 30, "quarenta": 40,
    "cinquenta": 50
}



def extrair_numeros(texto):
    numeros = []

    encontrados = re.findall(r'\d+', texto)

    for n in encontrados:
        # 🔥 se número for tipo 3020 → separar
        if len(n) == 4:
            numeros.append(int(n[:2]))
            numeros.append(int(n[2:]))
        else:
            numeros.append(int(n))

    # números por extenso
    for palavra in texto.split():
        if palavra in numeros_extenso:
            numeros.append(numeros_extenso[palavra])

    return numeros


def interpretar_comando(texto):
    texto = texto.lower()

    if "corrida" in texto:
        numeros = extrair_numeros(texto)

        if len(numeros) >= 2:
            return {
                "tipo": "corrida",
                "valor": numeros[0],
                "tempo": numeros[1]
            }

    return {"tipo": "desconhecido"}