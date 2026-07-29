class LEDController:


    COLORS={

        "idle":
        (50,50,50),


        "warm":
        (255,180,80),


        "happy":
        (255,255,100),


        "alert":
        (255,50,50)

    }



    def set(
        self,
        state
    ):


        color = (
            self.COLORS
            .get(
                state,
                (255,255,255)
            )
        )


        print(
            "LED:",
            color
        )