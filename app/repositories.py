from app.database import get_connection
from app.exceptions import ProdutoNaoEncontrado


class ProdutoRepository:

    def listar(self) -> list[dict]:
        with get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM produtos ORDER BY id")
            return cursor.fetchall()

    def buscar_por_id(self, produto_id: int) -> dict:
        with get_connection() as conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM produtos WHERE id = %s", (produto_id,))
            produto = cursor.fetchone()
        if not produto:
            raise ProdutoNaoEncontrado(f"Produto com id={produto_id} não encontrado.")
        return produto

    def criar(self, nome: str, preco: float, quantidade: int) -> int:
        sql = "INSERT INTO produtos (nome, preco, quantidade) VALUES (%s, %s, %s)"
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nome, preco, quantidade))
            conn.commit()
            return cursor.lastrowid

    def atualizar(self, produto_id: int, nome: str, preco: float, quantidade: int) -> None:
        self.buscar_por_id(produto_id)  # garante que existe
        sql = """
            UPDATE produtos
            SET nome = %s, preco = %s, quantidade = %s
            WHERE id = %s
        """
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(sql, (nome, preco, quantidade, produto_id))
            conn.commit()

    def deletar(self, produto_id: int) -> None:
        self.buscar_por_id(produto_id)  # garante que existe
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM produtos WHERE id = %s", (produto_id,))
            conn.commit()
