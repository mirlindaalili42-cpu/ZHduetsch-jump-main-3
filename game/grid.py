import tkinter as tk
import os
try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except Exception:
    PIL_AVAILABLE = False

from . import settings


# ---------------- Grid ----------------
class Grid:
    WIDTH =settings.WIDTH
    HEIGHT = settings.HEIGHT
    BACKGROUND_PATH = settings.BACKGROUND_PATH

    def __init__(self, cell_w=settings.CELL_W, cell_h=settings.CELL_H):
        """
        Rectangular cells:
          - cell_w: column width in pixels (here: 120)
          - cell_h: row height in pixels (here: 60)
          -> everything saved in the setting file
        """
        self.cell_w = int(cell_w)
        self.cell_h = int(cell_h)

        self.window = tk.Tk()
        self.window.title("Sprach-Runner Grid")
        
        #canvas
        self.canvas = tk.Canvas(
            self.window,
            width=self.WIDTH * self.cell_w,
            height=self.HEIGHT * self.cell_h,
            bg="white"
        )
        self.canvas.pack()
        self._bg_image_tk = None

    def draw_background(self):
        """Draw the background image scaled to the grid size (optional)."""
        if not PIL_AVAILABLE:
            print("ℹ️ Pillow not available; skipping background image.")
            return
        if not os.path.exists(self.BACKGROUND_PATH):
            print("⚠️ Background image not found:", self.BACKGROUND_PATH)
            return
        img = Image.open(self.BACKGROUND_PATH)
        img = img.resize((self.WIDTH * self.cell_w, self.HEIGHT * self.cell_h))
        self._bg_image_tk = ImageTk.PhotoImage(img)
        self.canvas.create_image(0, 0, anchor="nw", image=self._bg_image_tk)

    def draw_grid(self):
        """Draw grid lines using rectangular cell sizes."""
        # Vertical lines (columns)
        for x in range(self.WIDTH + 1):
            self.canvas.create_line(
                x * self.cell_w, 0,
                x * self.cell_w, self.HEIGHT * self.cell_h,
                fill="#888"
            )
        # Horizontal lines (rows)
        for y in range(self.HEIGHT + 1):
            self.canvas.create_line(
                0, y * self.cell_h,
                self.WIDTH * self.cell_w, y * self.cell_h,
                fill="#888"
            )

    def show(self): #starts the Tkinter window loop.
        self.window.mainloop()
