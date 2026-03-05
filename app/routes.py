from app.repositories import ProdutoRepository
from app.schemas import validar_produto
from app.exceptions import ProdutoNaoEncontrado, DadosInvalidos
from flask import Blueprint, jsonify, request

produtos_bp = Blueprint("produtos", __name__, url_prefix="/produtos")
repo = ProdutoRepository()


@produtos_bp.route("", methods=["GET"])
def listar_produtos():
    produtos = repo.listar()
    return jsonify({"data": produtos, "total": len(produtos)}), 200


@produtos_bp.route("/<int:produto_id>", methods=["GET"])
def buscar_produto(produto_id):
    produto = repo.buscar_por_id(produto_id)
    return jsonify({"data": produto}), 200


@produtos_bp.route("", methods=["POST"])
def criar_produto():
    dados = validar_produto(request.get_json(silent=True) or {})
    novo_id = repo.criar(dados["nome"], dados["preco"], dados["quantidade"])
    produto = repo.buscar_por_id(novo_id)
    return jsonify({"mensagem": "Produto criado com sucesso.", "data": produto}), 201


@produtos_bp.route("/<int:produto_id>", methods=["PUT"])
def atualizar_produto(produto_id):
    dados = validar_produto(request.get_json(silent=True) or {})
    repo.atualizar(produto_id, dados["nome"], dados["preco"], dados["quantidade"])
    produto = repo.buscar_por_id(produto_id)
    return jsonify({"mensagem": "Produto atualizado.", "data": produto}), 200


@produtos_bp.route("/<int:produto_id>", methods=["DELETE"])
def deletar_produto(produto_id):
    repo.deletar(produto_id)
    return jsonify({"mensagem": f"Produto {produto_id} deletado com sucesso."}), 200
