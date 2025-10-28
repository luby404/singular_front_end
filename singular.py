from core import Element, Component, Render


class Style:
    
    class direction:
        column:str = "column"
        row:str    = "row"

class BaseElement(Element):
    def __init__(self, name="div", content="", childs=None, style=None, attrs=None):
        super().__init__(name, content, childs, style, attrs)

    
    def on_click(self, callback:list["function"]):
        self.on("click", lambda e: callback())

    def on_change(self, callback=None):
        ...
    
    def on_hover(self, callback=None):
        ...

class View(BaseElement):
    """ vai servir como uma caixa onde teras as direções de leyout flex ou grid """
    def __init__(self, 
                *elements:list[Element], 
                direction:Style.direction=Style.direction.row, 
                padding=0,
                margin=0,
                background="#FFF",
                color:str="#000"

        ):
        super().__init__(
            name="div",
            childs=elements
        )

        self.padding    = padding
        self.margin     = margin
        self.background = background
        self.color      = color

        self.style = {
            "border": "1px solid red",
            "padding": f"{self.padding}px",
            "margin": f"{self.margin}px",
            "background-color": self.background,
            "color": self.color
        }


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


class Input(BaseElement):
    ...
    

class Table(BaseElement):
    ...

class ComboBox(BaseElement):
    ...

class CheckBox(BaseElement):
    ...



