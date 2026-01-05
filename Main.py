from game.grid import Grid
from game.player import Player
from game.word_manager import WordManager
from game.wort_dict import wort_dict, get_random_word
from game.start_screen import StartScreen
from game import settings
import random


def start_game(grid: Grid, start_screen: StartScreen):
    # Startscreen entfernen & Canvas leeren
    start_screen.destroy()
    grid.canvas.delete("all")

    # Spielfeld zeichnen
    grid.draw_background()
    grid.draw_grid()

    # Player erstellen
    player = Player(
        canvas=grid.canvas,
        cell_w=settings.CELL_W,
        cell_h=settings.CELL_H,
        grid_width=settings.WIDTH,
        grid_height=settings.HEIGHT,
        start_x=settings.WIDTH // 2,
        start_y=settings.HEIGHT - 1,
        image_path=settings.HEN_IMAGE_PATH
    )

    # WordManager erstellen
    wm = WordManager(
        canvas=grid.canvas,
        cell_w=settings.CELL_W,
        cell_h=settings.CELL_H,
        grid_width=settings.WIDTH,
        grid_height=settings.HEIGHT,
        font=("Helvetica", 16, "bold"),
        stop_row_from_bottom=settings.STOP_ROW_FROM_BOTTOM
    )

    
    wrong_words = set(wort_dict["Nicht-Züridütsch"].keys())

    message_id = None

    def clear_message():
        nonlocal message_id
        if message_id is not None:
            grid.canvas.delete(message_id)
            message_id = None

    def show_message(text: str, color: str):
        nonlocal message_id
        if message_id is not None:
            grid.canvas.delete(message_id)

        
        x = (settings.WIDTH * settings.CELL_W) // 2
        y = 30

        message_id = grid.canvas.create_text(
            x, y,
            text=text,
            font=("Helvetica", 20, "bold"),
            fill=color
        )
        grid.window.after(800, clear_message)

    
    def add_new_word():
        word, _is_dialect = get_random_word()
        wm.set_word(
            col=random.randint(0, settings.WIDTH - 1),
            word=word,
            start_row=0,
            width=1
        )

    def spawn_loop():
        add_new_word()
        grid.window.after(1500, spawn_loop)  # alle 1.5s neues Wort

    def check_collisions():
        player_cols = {player.x}
        player_rows = {player.y - 1, player.y}

        for left_col, row, width, item_id, text, stopped in wm.get_cells():
            word_cols = {left_col + i for i in range(width)}
            if (row in player_rows) and (player_cols & word_cols):
                is_wrong = text in wrong_words

                if is_wrong:
                    grid.canvas.itemconfig(item_id, fill="red")
                    show_message("Falsch!", "red")
                else:
                    grid.canvas.itemconfig(item_id, fill="green")
                    show_message("Richtig!", "green")

                # Wort nach kurzer Zeit entfernen 
                grid.window.after(200, lambda i=item_id: grid.canvas.delete(i))
                break
    def tick():
        wm.step_down(rows=1)
        check_collisions()
        grid.window.after(settings.TICK_MS, tick)

    # Steuerung 
    grid.canvas.focus_set()

    def handle_key(event):
        if event.keysym == "Left":
            player.move(-1)
            check_collisions()
        elif event.keysym == "Right":
            player.move(1)
            check_collisions()
        elif event.keysym == "space":
            player.jump()
            grid.window.after(settings.JUMP_PEAK_CHECK_MS, check_collisions)

    grid.window.bind("<Key>", handle_key)

    
    spawn_loop()
    tick()


def main():
    grid = Grid(
        cell_w=settings.CELL_W,
        cell_h=settings.CELL_H
    )

    start_screen = StartScreen(
        window=grid.window,
        canvas=grid.canvas,
        title="Züridütsch-Lernspiel",
        start_callback=lambda: start_game(grid, start_screen)
    )

    grid.show()


if __name__ == "__main__":
    main()
