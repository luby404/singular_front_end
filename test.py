from browser import document, html

class Element:
    def __init__(self, name: str = "div", content: str = "", childs: list = None, style: dict = None, attrs: dict = None):
        self.name = name
        self.content = content
        self.childs = childs or []
        self.style = style or {}
        self.attrs = attrs or {}
        self.dom_element = None

    def render(self):
        self.dom_element = html.ELEMENT(self.name)
        self.dom_element.html = self.content
        for child in self.childs:
            self.dom_element <= child.render()
        return self.dom_element

    def update(self):
        if self.dom_element:
            self.dom_element.html = self.content
            for i, child in enumerate(self.childs):
                if i < len(self.dom_element.children):
                    self.dom_element.children[i].html = child.content
                else:
                    self.dom_element <= child.render()

class Component:
    def __init__(self):
        self.state = {}
        self.element = None

    def render(self):
        return self.element.render()

    def update(self):
        self.element.update()

class CounterComponent(Component):
    def __init__(self):
        super().__init__()
        self.state = {"count": 0}
        self.element = Element("button", content=f"Clique aqui ({self.state['count']})")
        self.element.attrs["onclick"] = self.increment_count

    def increment_count(self):
        self.state["count"] += 1
        self.element.content = f"Clique aqui ({self.state['count']})"
        self.element.update()

class Render:
    def __init__(self, *components):
        self.components = components
        for component in self.components:
            document["root"] <= component.render()

    def update(self):
        document["root"].clear()
        for component in self.components:
            document["root"] <= component.render()

# Crie dois componentes e renderize-os
component1 = CounterComponent()
component2 = CounterComponent()
render = Render(component1, component2)