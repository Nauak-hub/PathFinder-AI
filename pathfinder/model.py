"""Modelo do ambiente: posições e mapa, sem algoritmos de busca."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    row: int
    col: int


class Grid:
    """Mapa retangular com movimentos ortogonais e custo unitário."""

    def __init__(self, rows: int, cols: int):
        if rows <= 0 or cols <= 0:
            raise ValueError("As dimensões devem ser positivas.")
        self._rows = rows
        self._cols = cols
        self._obstacles: set[Position] = set()
        self._start: Position | None = None
        self._goal: Position | None = None

    @property
    def rows(self) -> int:
        return self._rows

    @property
    def cols(self) -> int:
        return self._cols

    @property
    def obstacles(self) -> frozenset[Position]:
        return frozenset(self._obstacles)

    @property
    def start(self) -> Position | None:
        return self._start

    @property
    def goal(self) -> Position | None:
        return self._goal

    def is_inside(self, position: Position) -> bool:
        return 0 <= position.row < self.rows and 0 <= position.col < self.cols

    def is_valid(self, position: Position) -> bool:
        """Uma posição válida está dentro do mapa e não é um obstáculo."""
        return self.is_inside(position) and position not in self._obstacles

    def set_start(self, position: Position) -> None:
        if not self.is_valid(position):
            raise ValueError("Origem inválida.")
        self._start = position

    def set_goal(self, position: Position) -> None:
        if not self.is_valid(position):
            raise ValueError("Destino inválido.")
        self._goal = position

    def add_obstacle(self, position: Position) -> None:
        if not self.is_inside(position):
            raise ValueError("Obstáculo fora do mapa.")
        if position in (self.start, self.goal):
            raise ValueError("Origem e destino não podem ser bloqueados.")
        self._obstacles.add(position)

    def remove_obstacle(self, position: Position) -> None:
        self._obstacles.discard(position)

    def neighbors(self, position: Position) -> list[Position]:
        """Retorna células adjacentes livres; não realiza busca de caminhos."""
        if not self.is_valid(position):
            return []
        candidates = [Position(position.row - 1, position.col),
                      Position(position.row + 1, position.col),
                      Position(position.row, position.col - 1),
                      Position(position.row, position.col + 1)]
        return [candidate for candidate in candidates if self.is_valid(candidate)]
