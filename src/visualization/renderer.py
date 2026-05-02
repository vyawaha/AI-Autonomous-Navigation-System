import pygame
import time
import os

# =========================================================
# CONFIGURATION
# =========================================================

CELL_SIZE = 35

# =========================================================
# COLORS
# =========================================================

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GRAY = (200, 200, 200)
YELLOW = (255, 255, 0)

# =========================================================
# INITIALIZE PYGAME
# =========================================================

pygame.init()

# =========================================================
# CREATE REQUIRED FOLDERS
# =========================================================

os.makedirs("images", exist_ok=True)

os.makedirs(
    "images/screenshots",
    exist_ok=True
)

os.makedirs(
    "images/outputs",
    exist_ok=True
)

os.makedirs(
    "images/diagrams",
    exist_ok=True
)

# =========================================================
# SAVE SCREENSHOT
# =========================================================

def save_screenshot(screen, filename):

    try:

        pygame.image.save(screen, filename)

        print(f"Saved: {filename}")

    except Exception as e:

        print(f"Screenshot Error: {e}")

# =========================================================
# TOP INFO PANEL
# =========================================================

def draw_info_panel(
    screen,
    start_time,
    path_length,
    steps_completed,
    width,
    mission_completed=False
):

    font = pygame.font.SysFont(
        "Arial",
        22,
        bold=True
    )

    elapsed_time = time.time() - start_time

    # =====================================================
    # LEFT SIDE INFO
    # =====================================================

    timer_text = font.render(
        f"Time: {elapsed_time:.2f} sec",
        True,
        BLACK
    )

    path_text = font.render(
        f"Path Length: {path_length}",
        True,
        BLACK
    )

    steps_text = font.render(
        f"Steps Completed: {steps_completed}",
        True,
        BLACK
    )

    screen.blit(timer_text, (10, 10))

    screen.blit(path_text, (10, 40))

    screen.blit(steps_text, (10, 70))

    # =====================================================
    # RIGHT SIDE STATUS
    # =====================================================

    if mission_completed:

        status_text = font.render(
            "MISSION COMPLETED",
            True,
            GREEN
        )

    else:

        status_text = font.render(
            "NAVIGATION ACTIVE",
            True,
            RED
        )

    status_rect = status_text.get_rect(
        topright=(width - 10, 10)
    )

    screen.blit(status_text, status_rect)

# =========================================================
# MISSION COMPLETED OVERLAY
# =========================================================

def show_mission_completed(
    screen,
    width,
    height
):

    overlay = pygame.Surface((width, height))

    overlay.set_alpha(180)

    overlay.fill(BLACK)

    screen.blit(overlay, (0, 0))

    font = pygame.font.SysFont(
        "Arial",
        42,
        bold=True
    )

    text = font.render(
        "MISSION COMPLETED",
        True,
        YELLOW
    )

    text_rect = text.get_rect(
        center=(width // 2, height // 2)
    )

    screen.blit(text, text_rect)

    pygame.display.update()

# =========================================================
# DRAW GRID
# =========================================================

def draw_grid(
    screen,
    env,
    vehicle,
    path,
    goal
):

    for row in range(env.rows):

        for col in range(env.cols):

            rect = pygame.Rect(
                col * CELL_SIZE,
                row * CELL_SIZE,
                CELL_SIZE,
                CELL_SIZE
            )

            color = WHITE

            # Obstacles
            if env.grid[row][col] == 1:
                color = BLACK

            # Path
            if (row, col) in path:
                color = BLUE

            # Goal
            if (row, col) == goal:
                color = GREEN

            # Vehicle
            if (row, col) == vehicle.position:
                color = RED

            pygame.draw.rect(
                screen,
                color,
                rect
            )

            pygame.draw.rect(
                screen,
                GRAY,
                rect,
                1
            )

# =========================================================
# MAIN SIMULATION
# =========================================================

def run_simulation(
    env,
    vehicle,
    path,
    goal
):

    width = env.cols * CELL_SIZE

    height = env.rows * CELL_SIZE

    screen = pygame.display.set_mode(
        (width, height)
    )

    pygame.display.set_caption(
        "AI Autonomous Navigation System"
    )

    running = True

    path_index = 0

    clock = pygame.time.Clock()

    start_time = time.time()

    path_length = len(path)

    # =====================================================
    # INITIAL SCREENSHOT
    # =====================================================

    draw_grid(
        screen,
        env,
        vehicle,
        path,
        goal
    )

    draw_info_panel(
        screen,
        start_time,
        path_length,
        path_index,
        width
    )

    pygame.display.update()

    save_screenshot(
        screen,
        "images/screenshots/simulation_environment.png"
    )

    # =====================================================
    # MAIN LOOP
    # =====================================================

    while running:

        screen.fill(WHITE)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

        # =================================================
        # VEHICLE MOVEMENT
        # =================================================

        if path_index < len(path):

            vehicle.move(path[path_index])

            path_index += 1

            time.sleep(0.15)

        # =================================================
        # DRAW ENVIRONMENT
        # =================================================

        draw_grid(
            screen,
            env,
            vehicle,
            path,
            goal
        )

        # =================================================
        # DRAW TOP PANEL
        # =================================================

        draw_info_panel(
            screen,
            start_time,
            path_length,
            path_index,
            width
        )

        pygame.display.update()

        # =================================================
        # MID NAVIGATION SCREENSHOT
        # =================================================

        if path_index == len(path) // 2:

            save_screenshot(
                screen,
                "images/screenshots/path_planning_output.png"
            )

        # =================================================
        # FINAL SUCCESS
        # =================================================

        if path_index == len(path):

            # Draw final info panel
            draw_info_panel(
                screen,
                start_time,
                path_length,
                path_index,
                width,
                mission_completed=True
            )

            pygame.display.update()

            # Save successful navigation
            save_screenshot(
                screen,
                "images/screenshots/successful_navigation.png"
            )

            print(
                "Destination Reached Successfully!"
            )

            # Show overlay
            show_mission_completed(
                screen,
                width,
                height
            )

            # Save overlay screenshot
            save_screenshot(
                screen,
                "images/screenshots/mission_completed.png"
            )

            # Keep visible
            time.sleep(5)

            running = False

        clock.tick(60)

    pygame.quit()