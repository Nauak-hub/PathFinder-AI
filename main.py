"""Demonstração da infraestrutura, sem execução de algoritmos de IA."""
from pathfinder.model import Grid, Position


def render_grid(grid: Grid) -> str:
    lines = []
    for row in range(grid.rows):
        cells = []
        for col in range(grid.cols):
            position = Position(row, col)
            if position == grid.start == grid.goal:
                symbol = "B"
            elif position == grid.start:
                symbol = "S"
            elif position == grid.goal:
                symbol = "D"
            elif position in grid.obstacles:
                symbol = "#"
            else:
                symbol = "."
            cells.append(symbol)
        lines.append(" ".join(cells))
    return "\n".join(lines)


def main():
    grid = Grid(6, 8)
    grid.set_start(Position(1, 1))
    grid.set_goal(Position(4, 6))
    for position in (Position(2, 2), Position(2, 3), Position(2, 4), Position(3, 4)):
        grid.add_obstacle(position)
    print("PathFinder AI - Fase 02")
    print(render_grid(grid))
    print("S: origem | D: destino | #: obstáculo | .: livre | B: ambos")
    print("Vizinhos livres da origem:", grid.neighbors(grid.start))
    print("Algoritmos de busca: ainda não implementados.")


if __name__ == "__main__":
    main()
