"""Contratos de busca. O núcleo dos algoritmos pertence à Fase 03."""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from .model import Grid, Position


@dataclass
class SearchResult:
    found: bool
    path: list[Position]
    explored_count: int
    cost: int
    elapsed_ms: float


class SearchAlgorithm(ABC):
    @abstractmethod
    def search(self, grid: Grid) -> SearchResult:
        """Contrato comum para os futuros algoritmos."""
        raise NotImplementedError


class BFS(SearchAlgorithm):
    def search(self, grid: Grid) -> SearchResult:
        raise NotImplementedError("BFS: implementação reservada para a Fase 03.")


class DFS(SearchAlgorithm):
    def search(self, grid: Grid) -> SearchResult:
        raise NotImplementedError("DFS: implementação reservada para a Fase 03.")


class AStar(SearchAlgorithm):
    def search(self, grid: Grid) -> SearchResult:
        raise NotImplementedError("A*: implementação reservada para a Fase 03.")
