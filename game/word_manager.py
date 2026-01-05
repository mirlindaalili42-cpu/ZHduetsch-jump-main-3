class WordManager:
    def __init__(self, canvas, cell_w, cell_h, grid_width, grid_height,
                 font=("Helvetica", 16, "bold"), stop_row_from_bottom=4):
        """
        Manages words placed on the grid (as Canvas text items).
        Supports single-column words (width=1) and multi-column words (e.g., width=2).
        Words move down by rows and stop at `stop_row = grid_height - stop_row_from_bottom`.
        """
        self.canvas = canvas
        self.cell_w = cell_w
        self.cell_h = cell_h
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.font = font

        # Items keyed by their left-most column:
        # { col: {"id","col","row","text","width","stopped"} }
        self.items = {}

        # Stop row (absolute index). With HEIGHT=12 and stop_row_from_bottom=4 -> stop_row=8
        self.stop_row = max(0, grid_height - stop_row_from_bottom)

    def _center_xy(self, left_col, row, width=1):
        """Center (cx, cy) for a word spanning `width` columns at (left_col, row)."""
        cx = (left_col + width / 2) * self.cell_w
        cy = row * self.cell_h + self.cell_h / 2
        return cx, cy

    def clear(self):
        for entry in self.items.values():
            self.canvas.delete(entry["id"])
        self.items.clear()

    def set_words(self, words, start_row=0):
        """
        Place one word per column (width=1), centered in the cell.
        They will move down via `step_down(...)` until `self.stop_row`.
        """
        self.clear()
        r = max(0, min(start_row, self.grid_height - 1))
        for col, word in enumerate(words[:self.grid_width]):
            x, y = self._center_xy(col, r, width=1)
            item_id = self.canvas.create_text(
                x, y, text=word, font=self.font, fill="black",
                anchor="center"
            )
            self.items[col] = {
                "id": item_id, "col": col, "row": r, "text": word,
                "width": 1, "stopped": (r >= self.stop_row)
            }

    def set_word(self, col: int, word: str, start_row: int, width: int = 2):
        """
        Place a single word spanning `width` columns at (col, start_row).
        Useful for aligning a 2-column word exactly above the player's columns.
        """
        width = max(1, int(width))
        width = min(width, max(1, self.grid_width - col))
        col = max(0, min(col, self.grid_width - width))
        r = max(0, min(start_row, self.grid_height - 1))

        # Overwrite existing word starting at this col (if any)
        if col in self.items:
            self.canvas.delete(self.items[col]["id"])
            del self.items[col]

        x, y = self._center_xy(col, r, width=width)
        item_id = self.canvas.create_text(
            x, y, text=word, font=self.font, fill="black",
            anchor="center"
        )
        self.items[col] = {
            "id": item_id, "col": col, "row": r, "text": word,
            "width": width, "stopped": (r >= self.stop_row)
        }

    def step_down(self, rows=1):
        """Move all words down by `rows` grid cells; stop at `self.stop_row`."""
        if rows <= 0:
            return
        for left_col, entry in list(self.items.items()):
            if entry["stopped"]:
                continue
            target_row = min(entry["row"] + rows, self.stop_row)
            entry["row"] = target_row

            x, y = self._center_xy(entry["col"], target_row, width=entry["width"])
            self.canvas.coords(entry["id"], x, y)

            if target_row == self.stop_row:
                entry["stopped"] = True

    def get_cells(self):
        """Return list of (left_col, row, width, item_id, text, stopped)."""
        return [
            (e["col"], e["row"], e["width"], e["id"], e["text"], e["stopped"])
            for e in self.items.values()
        ]