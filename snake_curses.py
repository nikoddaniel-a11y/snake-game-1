# Terminal Snake game using curses (no pygame)
# Run in a terminal: python snake_curses.py

import curses
import random
import time

WIDTH, HEIGHT = 40, 20  # play area (columns, rows)
CELL_CHAR = "█"
FOOD_CHAR = "●"
BORDER_CHAR = "#"
FPS = 10  # base frames per second

def place_food(snake):
    while True:
        f = (random.randrange(1, WIDTH - 1), random.randrange(1, HEIGHT - 1))
        if f not in snake:
            return f

def draw(stdscr, snake, food, score, game_over):
    stdscr.clear()
    # draw border
    for x in range(WIDTH):
        stdscr.addstr(0, x, BORDER_CHAR)
        stdscr.addstr(HEIGHT - 1, x, BORDER_CHAR)
    for y in range(1, HEIGHT - 1):
        stdscr.addstr(y, 0, BORDER_CHAR)
        stdscr.addstr(y, WIDTH - 1, BORDER_CHAR)

    # draw food and snake
    fx, fy = food
    stdscr.addstr(fy, fx, FOOD_CHAR)
    for i, (x, y) in enumerate(snake):
        stdscr.addstr(y, x, CELL_CHAR if i == 0 else CELL_CHAR)

    # info
    stdscr.addstr(HEIGHT, 0, f" Score: {score}  (Arrows / WASD to move, Q to quit) ")
    if game_over:
        midx = WIDTH // 2 - 10
        midy = HEIGHT // 2
        stdscr.addstr(midy, midx, " GAME OVER - Press any key to restart ")

    stdscr.refresh()

def main(stdscr):
    curses.curs_set(0)
    stdscr.nodelay(True)
    stdscr.keypad(True)

    start_x = WIDTH // 2
    start_y = HEIGHT // 2
    snake = [(start_x - i, start_y) for i in range(4)]
    dir_x, dir_y = 1, 0
    food = place_food(snake)
    score = 0
    game_over = False

    delay = 1.0 / FPS
    last_time = time.time()

    while True:
        now = time.time()
        elapsed = now - last_time
        if elapsed < delay:
            time.sleep(delay - elapsed)
        last_time = time.time()

        key = stdscr.getch()
        if key != -1:
            if key in (ord('q'), ord('Q')):
                break
            if not game_over:
                if key in (curses.KEY_LEFT, ord('a'), ord('A')) and (dir_x, dir_y) != (1, 0):
                    dir_x, dir_y = -1, 0
                elif key in (curses.KEY_RIGHT, ord('d'), ord('D')) and (dir_x, dir_y) != (-1, 0):
                    dir_x, dir_y = 1, 0
                elif key in (curses.KEY_UP, ord('w'), ord('W')) and (dir_x, dir_y) != (0, 1):
                    dir_x, dir_y = 0, -1
                elif key in (curses.KEY_DOWN, ord('s'), ord('S')) and (dir_x, dir_y) != (0, -1):
                    dir_x, dir_y = 0, 1
            else:
                # restart on any key (except q handled above)
                start_x = WIDTH // 2
                start_y = HEIGHT // 2
                snake = [(start_x - i, start_y) for i in range(4)]
                dir_x, dir_y = 1, 0
                food = place_food(snake)
                score = 0
                game_over = False

        if not game_over:
            head = (snake[0][0] + dir_x, snake[0][1] + dir_y)
            # wall collision
            if head[0] <= 0 or head[0] >= WIDTH - 1 or head[1] <= 0 or head[1] >= HEIGHT - 1:
                game_over = True
            elif head in snake:
                game_over = True
            else:
                snake.insert(0, head)
                if head == food:
                    score += 1
                    food = place_food(snake)
                    # speed up a little with score
                    FPS_local = min(25, FPS + score // 4)
                    delay = 1.0 / FPS_local
                else:
                    snake.pop()

        draw(stdscr, snake, food, score, game_over)

if __name__ == "__main__":
    curses.wrapper(main)
