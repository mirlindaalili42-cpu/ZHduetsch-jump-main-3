

import os
from PIL import Image, ImageTk, ImageOps

class Player:
    def __init__(self, canvas, cell_w, cell_h, grid_width, grid_height,
                 start_x, start_y, image_path):
        self.canvas = canvas
        self.cell_w = cell_w
        self.cell_h = cell_h
        self.grid_width = grid_width
        self.grid_height = grid_height

        # Footprint in grid cells
        self.width_cols = 1
        self.height_rows = 2

        self.x = start_x            # left column
        self.y = start_y            # bottom row
        self.is_jumping = False

        # Load and prep hen image
        self.using_image = False
        if os.path.exists(image_path):
            img = Image.open(image_path).convert("RGBA")
            # Optional: make pure white transparent
            datas = img.getdata()
            img.putdata([(r, g, b, 0) if (r, g, b) == (255, 255, 255) else (r, g, b, a)
                         for (r, g, b, a) in datas])
            # Resize to 1×2 cells
            img = img.resize((self.cell_w * self.width_cols, self.cell_h * self.height_rows))
            self.img_right = ImageTk.PhotoImage(img)
            self.img_left  = ImageTk.PhotoImage(ImageOps.mirror(img))
            self.player_img = self.img_right
            self.using_image = True
        else:
            print(f"⚠️ Hen image not found at {image_path}. Falling back to rectangle.")

        # Place sprite
        left   = self.x * self.cell_w
        top    = (self.y - (self.height_rows - 1)) * self.cell_h
        if self.using_image:
            self.sprite = self.canvas.create_image(left, top, anchor="nw", image=self.player_img)
        else:
            right  = left + self.width_cols * self.cell_w
            bottom = top  + self.height_rows * self.cell_h
            self.sprite = self.canvas.create_rectangle(left, top, right, bottom,
                                                       fill="#ffcc66", outline="#aa7e2c")

    def move(self, dx: int):
        new_x = self.x + dx
        # Allow last column (width=1 → <= grid_width - 1)
        if 0 <= new_x <= self.grid_width - self.width_cols:
            self.x = new_x
            if self.using_image:
                if dx > 0:
                    self.player_img = self.img_right
                elif dx < 0:
                    self.player_img = self.img_left
                self.canvas.itemconfig(self.sprite, image=self.player_img)
            self.canvas.move(self.sprite, dx * self.cell_w, 0)

    def jump(self):
        if self.is_jumping:
            return
        # prevent going above top (height_rows=2 → bottom y must remain >= 1)
        if self.y == self.height_rows:
            return

        self.is_jumping = True
        # Up 2 rows
        self.y -= 2
        self.canvas.move(self.sprite, 0, -2 * self.cell_h)

        def fall_back():
            # prevent falling below grid
            if self.y <= self.grid_height - 1 - (self.height_rows - 1):
                self.y += 2
                self.canvas.move(self.sprite, 0, 2 * self.cell_h)
            self.is_jumping = False

        self.canvas.after(100, fall_back)
