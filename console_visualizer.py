from visualizer import Visualizer

class ConsoleVisualizer(Visualizer):
    def __init__(self, grid, paths=None, allocated_spots=None):
        super().__init__(grid, paths)
        self.allocated_spots = allocated_spots or {}

    def render(self):
        """Print clean ASCII grid to console"""
        disp_rows = 2 * self._grid.rows + 1
        disp_cols = self._grid.cols + 2
        
        # Build display grid with paths marked
        display = [row[:] for row in self._grid.display_grid]
        
        # Mark path roads with '*'
        for path in self._paths:
            for i in range(len(path) - 1):
                x1, y1 = path[i]
                x2, y2 = path[i+1]
                # Mark the road connector cell
                road_row = x1 + (x2 - x1)
                road_col = y1 + (y2 - y1)
                if 0 <= road_row < disp_rows and 0 <= road_col < disp_cols:
                    display[road_row][road_col] = '*'
                # Mark the parking cell if it's a path step
                if x1 % 2 == 1 and 0 < y1 < disp_cols - 1:
                    display[x1][y1] = '*'
        
        # Mark allocated spots
        for (log_r, log_c), label in self.allocated_spots.items():
            dr, dc = 2 * log_r + 1, log_c + 1
            display[dr][dc] = label
        
        # Print grid with clean formatting
        for i in range(disp_rows):
            row_str = ""
            for j in range(disp_cols):
                cell = display[i][j]
                if cell == ' ':
                    row_str += ".  "
                else:
                    row_str += f"{cell}  "
            print(row_str.rstrip())
        print()

    def display_metrics(self, stats):
        print(f"Allocated Parking Spot: Row = {stats.get('spot_row')}, Column = {stats.get('spot_col')}")
        print(f"Total Path Cost (moves): {stats.get('path_cost')}")
        print(f"Total Cells in Path: {stats.get('path_length')}")

    def highlight_path(self, path):
        pass