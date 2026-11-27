import pygame
import sys


class Settings:
    def __init__(self, screen, width, height, font, small_font, huge_font):
        self.screen = screen
        self.width = width
        self.height = height

        self.font = font
        self.small_font = small_font
        self.huge_font = huge_font

        self.open = False

        self.music_enabled = True
        self.music_volume = 0.5
        self.fullscreen = False

        self.music_button = pygame.Rect(
            width // 2 - 150,
            250,
            300,
            55
        )

        self.fullscreen_button = pygame.Rect(
            width // 2 - 150,
            320,
            300,
            55
        )

        self.back_button = pygame.Rect(
            width // 2 - 150,
            500,
            300,
            55
        )

    def toggle(self):
        self.open = not self.open

        if self.open:
            pygame.mixer.music.pause()
        else:
            if self.music_enabled:
                pygame.mixer.music.unpause()

    def draw_button(self, rect, text):
        pygame.draw.rect(
            self.screen,
            (50, 50, 50),
            rect
        )

        pygame.draw.rect(
            self.screen,
            (255, 255, 255),
            rect,
            2
        )

        text_surface = self.font.render(
            text,
            True,
            (255, 255, 255)
        )

        text_x = rect.centerx - text_surface.get_width() // 2
        text_y = rect.centery - text_surface.get_height() // 2

        self.screen.blit(
            text_surface,
            (text_x, text_y)
        )

    def draw(self):

        overlay = pygame.Surface(
            (self.width, self.height)
        )

        overlay.set_alpha(230)
        overlay.fill((0, 0, 0))

        self.screen.blit(
            overlay,
            (0, 0)
        )

        title = self.huge_font.render(
            "SETTINGS",
            True,
            (255, 255, 0)
        )

        self.screen.blit(
            title,
            (
                self.width // 2 - title.get_width() // 2,
                70
            )
        )

        # MUSIC

        music_text = self.font.render(
            f"Music: {'ON' if self.music_enabled else 'OFF'}",
            True,
            (255, 255, 255)
        )

        self.screen.blit(
            music_text,
            (
                self.width // 2 - music_text.get_width() // 2,
                170
            )
        )

        self.draw_button(
            self.music_button,
            "Toggle Music"
        )

        # FULLSCREEN

        fullscreen_text = self.font.render(
            f"Fullscreen: {'ON' if self.fullscreen else 'OFF'}",
            True,
            (255, 255, 255)
        )

        self.screen.blit(
            fullscreen_text,
            (
                self.width // 2 - fullscreen_text.get_width() // 2,
                315
            )
        )

        self.draw_button(
            self.fullscreen_button,
            "Toggle Fullscreen"
        )

        # CONTROLS

        controls = [
            "WASD / Arrows = Move",
            "Mouse = Aim / Shoot",
            "E = Special Attack",
            "B = Bomb"
        ]

        y = 390

        for control in controls:

            text = self.small_font.render(
                control,
                True,
                (255, 255, 255)
            )

            self.screen.blit(
                text,
                (
                    self.width // 2 - text.get_width() // 2,
                    y
                )
            )

            y += 25

        # BACK BUTTON

        self.draw_button(
            self.back_button,
            "BACK TO GAME"
        )

    def handle_event(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                self.toggle()
                return True

        if not self.open:
            return False

        if event.type == pygame.MOUSEBUTTONDOWN:

            mouse_pos = pygame.mouse.get_pos()

            # MUSIC
            if self.music_button.collidepoint(mouse_pos):

                self.music_enabled = not self.music_enabled

                if self.music_enabled:

                    pygame.mixer.music.set_volume(
                        self.music_volume
                    )

                    pygame.mixer.music.unpause()

                else:

                    pygame.mixer.music.pause()

                return True

            # FULLSCREEN
            if self.fullscreen_button.collidepoint(mouse_pos):

                self.fullscreen = not self.fullscreen

                if self.fullscreen:

                    self.screen = pygame.display.set_mode(
                        (self.width, self.height),
                        pygame.FULLSCREEN
                    )

                else:

                    self.screen = pygame.display.set_mode(
                        (self.width, self.height)
                    )

                return True

            # BACK
            if self.back_button.collidepoint(mouse_pos):

                self.open = False

                if self.music_enabled:
                    pygame.mixer.music.unpause()

                return True

        return self.open