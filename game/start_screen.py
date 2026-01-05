#this is the code for the start screen
import tkinter as tk
from PIL import Image, ImageTk
from game import settings


class StartScreen:
    def __init__(self, window, canvas, title, start_callback):
        self.window = window
        self.canvas = canvas
        self.start_callback = start_callback

        # Canvas-Größe
        self.window.update_idletasks()
        self.w = self.canvas.winfo_width()
        self.h = self.canvas.winfo_height()

        # Hintergrundbild
        bg = Image.open(settings.BACKGROUND_PATH)
        bg = bg.resize((self.w, self.h), Image.LANCZOS)
        self.bg_image = ImageTk.PhotoImage(bg)

        self.bg_id = self.canvas.create_image(
            0, 0, anchor="nw", image=self.bg_image
        )

        # Titel
        self.title_id = self.canvas.create_text(
            self.w // 2,
            90,
            text=title,
            font=("Helvetica", 48, "bold"),
            fill="black"
        )

        # Henne
        hen = Image.open(settings.HEN_IMAGE_PATH)

        target_h = settings.CELL_H * 2
        scale = target_h / hen.height
        target_w = int(hen.width * scale)

        hen = hen.resize((target_w, target_h), Image.LANCZOS)
        self.hen_image = ImageTk.PhotoImage(hen)

        hen_x = (self.w - target_w) // 2
        hen_y = self.h - target_h

        self.hen_id = self.canvas.create_image(
            hen_x,
            hen_y,
            anchor="nw",
            image=self.hen_image
        )

        # START-BUTTON
        btn_w = 220
        btn_h = 70

        self.btn_x1 = self.w // 2 - btn_w // 2
        self.btn_y1 = self.h // 2 - btn_h // 2
        self.btn_x2 = self.btn_x1 + btn_w
        self.btn_y2 = self.btn_y1 + btn_h

        # Button-Rechteck
        self.button_rect = self.canvas.create_rectangle(
            self.btn_x1,
            self.btn_y1,
            self.btn_x2,
            self.btn_y2,
            fill="orange",
            outline="black",
            width=3
        )

        # Button-Text
        self.button_text = self.canvas.create_text(
            self.w // 2,
            self.h // 2,
            text="START",
            font=("Helvetica", 22, "bold"),
            fill="black"
        )

        # Klick-Events
        self.canvas.tag_bind(
            self.button_rect,
            "<Button-1>",
            lambda e: self.start_callback()
        )
        self.canvas.tag_bind(
            self.button_text,
            "<Button-1>",
            lambda e: self.start_callback()
        )

        # Blink-Logik
        self._colors = ["orange", "gold"]
        self._color_index = 0
        self._blinking = True
        self.window.after(0, self._blink)

    # Blink-Funktion
    def _blink(self):
        if not self._blinking:
            return

        self.canvas.itemconfig(
            self.button_rect,
            fill=self._colors[self._color_index]
        )

        self._color_index = (self._color_index + 1) % len(self._colors)
        self.window.after(500, self._blink)

    # StartScreen entfernen
    def destroy(self):
        self._blinking = False
        self.canvas.delete(self.bg_id)
        self.canvas.delete(self.title_id)
        self.canvas.delete(self.hen_id)
        self.canvas.delete(self.button_rect)
        self.canvas.delete(self.button_text)