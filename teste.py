from os import walk

caminho = r"C:\Users\Target\Desktop\teste_sicom"

dados_emp = {}
dados_lqd = {}
dados_ops = {}

def leitura(caminho):
    with open(caminho, "r") as csv:
        lista = []
        for row in csv.read().split("\n"):
            lista.append(row.split(";"))
        return lista

for caminho_completo, nao_sabe, arquivos in walk(caminho):
    for arquivo in arquivos:
        if "emp" in arquivo.lower():
            lista = leitura(rf"{caminho_completo}\\{arquivo}")
            for sep in lista:
                if sep[0] == "11":

                    chave = f"{sep[2]};{sep[3]}"
                    valor = float(sep[-1].replace(",", "."))

                    if chave in dados_emp:
                        dados_emp[chave] += valor
                    else:
                        dados_emp[chave] = valor
        elif "lqd" in arquivo.lower():
            lista = leitura(rf"{caminho_completo}\\{arquivo}")
            n_emp = ""
            for sep in lista:
                if sep[0] == "10":
                    n_emp = sep[5]
                elif sep[0] == "11":
                    chave = f"{n_emp};{sep[2]}"
                    valor = float(sep[-1].replace(",", "."))

                    if chave in dados_lqd:
                        dados_lqd[chave] += valor
                    else:
                        dados_lqd[chave] = valor
        elif "ops" in arquivo.lower():
            lista = leitura(rf"{caminho_completo}\\{arquivo}")
            for sep in lista:
                if sep[0] == "11":

                    chave = f"{sep[6]};{sep[10]}"
                    valor = float(sep[12].replace(",", "."))

                    if chave in dados_ops:
                        dados_ops[chave] += valor
                    else:
                        dados_ops[chave] = valor



for chave in (dados_emp | dados_lqd | dados_ops):
    if chave in dados_emp:
        valor_emp = round(dados_emp[chave], 2)
    else:
        valor_emp = 0
    if chave in dados_lqd:
        valor_lqd = round(dados_lqd[chave], 2)
    else:
        valor_lqd = 0
    if chave in dados_ops:
        valor_ops = round(dados_ops[chave], 2)
    else:
        valor_ops = 0
    print(f"{chave};{valor_emp};{valor_lqd};{valor_ops}")

    # hopihupioh


