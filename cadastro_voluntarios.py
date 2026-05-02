"""
Sistema de Cadastro de Voluntários
Projeto de Extensão III - Engenharia de Software
ONG Mãos Solidárias
"""

import json
import os
from datetime import datetime

ARQUIVO_DADOS = "voluntarios.json"

def carregar_dados():
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salvar_dados(voluntarios):
    with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
        json.dump(voluntarios, f, ensure_ascii=False, indent=2)

def gerar_id(voluntarios):
    if not voluntarios:
        return 1
    return max(v["id"] for v in voluntarios) + 1

def cadastrar_voluntario(voluntarios):
    print("\n===== CADASTRAR NOVO VOLUNTÁRIO =====")
    nome = input("Nome completo: ").strip()
    if not nome:
        print("Nome não pode ser vazio.")
        return

    email = input("E-mail: ").strip()
    telefone = input("Telefone: ").strip()
    area = input("Área de atuação (ex: saúde, educação, tecnologia): ").strip()
    disponibilidade = input("Disponibilidade (ex: fins de semana, noturno): ").strip()

    voluntario = {
        "id": gerar_id(voluntarios),
        "nome": nome,
        "email": email,
        "telefone": telefone,
        "area": area,
        "disponibilidade": disponibilidade,
        "data_cadastro": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "ativo": True
    }

    voluntarios.append(voluntario)
    salvar_dados(voluntarios)
    print(f"\n✓ Voluntário '{nome}' cadastrado com sucesso! ID: {voluntario['id']}")

def listar_voluntarios(voluntarios):
    print("\n===== LISTA DE VOLUNTÁRIOS =====")
    ativos = [v for v in voluntarios if v["ativo"]]
    if not ativos:
        print("Nenhum voluntário cadastrado.")
        return
    for v in ativos:
        print(f"\n[ID: {v['id']}] {v['nome']}")
        print(f"  E-mail: {v['email']} | Tel: {v['telefone']}")
        print(f"  Área: {v['area']} | Disponibilidade: {v['disponibilidade']}")
        print(f"  Cadastrado em: {v['data_cadastro']}")

def buscar_voluntario(voluntarios):
    print("\n===== BUSCAR VOLUNTÁRIO =====")
    termo = input("Digite nome ou área para buscar: ").strip().lower()
    resultados = [
        v for v in voluntarios
        if termo in v["nome"].lower() or termo in v["area"].lower()
    ]
    if not resultados:
        print("Nenhum voluntário encontrado.")
        return
    print(f"\n{len(resultados)} resultado(s) encontrado(s):")
    for v in resultados:
        status = "Ativo" if v["ativo"] else "Inativo"
        print(f"  [ID: {v['id']}] {v['nome']} - {v['area']} ({status})")

def desativar_voluntario(voluntarios):
    print("\n===== DESATIVAR VOLUNTÁRIO =====")
    try:
        vid = int(input("Digite o ID do voluntário a desativar: "))
    except ValueError:
        print("ID inválido.")
        return
    for v in voluntarios:
        if v["id"] == vid:
            v["ativo"] = False
            salvar_dados(voluntarios)
            print(f"✓ Voluntário '{v['nome']}' desativado.")
            return
    print("Voluntário não encontrado.")

def relatorio(voluntarios):
    print("\n===== RELATÓRIO GERAL =====")
    total = len(voluntarios)
    ativos = sum(1 for v in voluntarios if v["ativo"])
    inativos = total - ativos

    areas = {}
    for v in voluntarios:
        a = v["area"].lower()
        areas[a] = areas.get(a, 0) + 1

    print(f"Total de voluntários cadastrados : {total}")
    print(f"Ativos                           : {ativos}")
    print(f"Inativos                         : {inativos}")
    print("\nVoluntários por área:")
    for area, qtd in sorted(areas.items(), key=lambda x: -x[1]):
        print(f"  {area.capitalize()}: {qtd}")

def menu():
    print("\n" + "="*40)
    print("  SISTEMA DE CADASTRO DE VOLUNTÁRIOS")
    print("         ONG Mãos Solidárias")
    print("="*40)
    print("1. Cadastrar novo voluntário")
    print("2. Listar voluntários")
    print("3. Buscar voluntário")
    print("4. Desativar voluntário")
    print("5. Relatório geral")
    print("0. Sair")
    print("="*40)
    return input("Escolha uma opção: ").strip()

def main():
    voluntarios = carregar_dados()
    while True:
        opcao = menu()
        if opcao == "1":
            cadastrar_voluntario(voluntarios)
        elif opcao == "2":
            listar_voluntarios(voluntarios)
        elif opcao == "3":
            buscar_voluntario(voluntarios)
        elif opcao == "4":
            desativar_voluntario(voluntarios)
        elif opcao == "5":
            relatorio(voluntarios)
        elif opcao == "0":
            print("\nEncerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()
