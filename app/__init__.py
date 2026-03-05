from flask import Flask, jsonify
from app.config import Config
from app.routes import produtos_bp
from app.exceptions import ProdutoNaoEncontrado, DadosInvalidos


def create_app() -> Flask:
    app = Flask(__name__)

    app.register_blueprint(produtos_bp)

    @app.errorhandler(ProdutoNaoEncontrado)
    def handle_not_found(e):
        return jsonify({"erro": str(e)}), 404

    @app.errorhandler(DadosInvalidos)
    def handle_invalid(e):
        return jsonify({"erro": "Dados inválidos.", "detalhes": e.args[0]}), 422

    @app.errorhandler(Exception)
    def handle_generic(e):
        app.logger.exception("Erro inesperado: %s", e)
        return jsonify({"erro": "Erro interno no servidor."}), 500

    @app.route("/health")
    def health():
        return jsonify({"status": "ok"}), 200

    return app