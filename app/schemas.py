from app.exceptions import DadosInvalidos

def validar_produto(dados: dict, parcial: bool = False) -> dict:
    """
    Valida os campos de um produto.
    Se `parcial=True`, campos ausentes são ignorados (útil para PATCH).
    """
    campos_obrigatorios = ["nome", "preco", "quantidade"]
    erros = []

    if not parcial:
        for campo in campos_obrigatorios:
            if campo not in dados:
                erros.append(f"Campo '{campo}' é obrigatório.")

    if "nome" in dados:
        if not isinstance(dados["nome"], str) or not dados["nome"].strip():
            erros.append("'nome' deve ser uma string não vazia.")

    if "preco" in dados:
        try:
            preco = float(dados["preco"])
            if preco < 0:
                raise ValueError
            dados["preco"] = round(preco, 2)
        except (ValueError, TypeError):
            erros.append("'preco' deve ser um número positivo.")

    if "quantidade" in dados:
        try:
            qtd = int(dados["quantidade"])
            if qtd < 0:
                raise ValueError
            dados["quantidade"] = qtd
        except (ValueError, TypeError):
            erros.append("'quantidade' deve ser um inteiro não negativo.")

    if erros:
        raise DadosInvalidos(erros)

    return dados
