from core import Element, Component


class Button(Element):
    def __init__(self, text:str, on_click=None):
        super().__init__(name="button", content=text)

        self.on("click", on_click)


