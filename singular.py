from core import Element, Component, Render


class BaseElement(Element):
    def __init__(self, name="div", content="", childs=None, style=None, attrs=None):
        super().__init__(name, content, childs, style, attrs)

    
    def on_click(self, callback:list["function"]):
        self.on("click", lambda e: callback())

    def on_change(self, callback=None):
        ...
    
    def on_hover(self, callback=None):
        ...


class Text(BaseElement):
    def __init__(self, text:str):
        super().__init__(
            name="span",
            content=text
        )



class Button(BaseElement):
    def __init__(self, text:str, on_click=None):
        super().__init__(name="button", content=text)

        if on_click: self.on_click(on_click)




