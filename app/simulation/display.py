import pygame



class LampDisplay:


    def __init__(self):


        pygame.init()


        self.screen = pygame.display.set_mode(

            (800,600)

        )


        pygame.display.set_caption(
            "LeLamp Simulation"
        )



    def render(
        self,
        state,
        light
    ):


        self.screen.fill(
            (20,20,20)
        )


        font = pygame.font.Font(

            None,

            40

        )


        text = font.render(

            f"STATE: {state}",

            True,

            (255,255,255)

        )


        self.screen.blit(

            text,

            (50,50)

        )


        light_text = font.render(

            f"LIGHT: {light}",

            True,

            (255,255,255)

        )


        self.screen.blit(

            light_text,

            (50,120)

        )


        pygame.display.flip()