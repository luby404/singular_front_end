from browser import document, html, window

# Guarda componentes montados
_components = {}


class Element:
    def __init__(self, name="div", content="", childs=None, style=None, attrs=None):
        self.name = name
        self.content = content
        self.childs = childs or []
        self.style = style or {}
        self.attrs = attrs or {}
        self._el = None  # elemento real Brython

    def add_child(self, element: "Element"):
        self.childs.append(element)

    def set_style(self, key: str, value: str):
        self.style[key] = value

    def set_attr(self, key: str, value: str):
        self.attrs[key] = value

    def on(self, event: str, handler):
        """Associa um evento Brython (ex: 'click') a uma função Python."""
        if self._el:
            self._el.bind(event, handler)
        else:
            # guarda pra associar depois de renderizar
            self.attrs[f"on_{event}"] = handler

    def render(self):
        """Cria o elemento real do Brython"""
        el = getattr(html, self.name.upper(), html.DIV)()
        self._el = el

        if self.content:
            el <= self.content

        # aplica estilos
        for k, v in self.style.items():
            el.style[k] = v

        # aplica atributos e eventos
        for k, v in self.attrs.items():
            if callable(v):  # evento atrasado
                el.bind(k.replace("on_", ""), v)
            else:
                el.attrs[k] = v

        # renderiza filhos
        for child in self.childs:
            el <= child.render()

        return el

class Component:
    def __init__(self):
        self.state = {}
        self.element = None

    def set_state(self, new_state: dict):
        self.state.update(new_state)
        self.update()

    def render(self) -> Element:
        raise NotImplementedError

    def mount(self):
        root = self.render()
        self.element = root
        return root.render()

    def update(self):
        new_root = self.render().render()
        old_root = self.element._el
        old_root.replaceWith(new_root)
        self.element._el = new_root


class Render:
    def __init__(self, *components: Component):
        # Monta o componente automaticamente
        for component in components: document["app"] <= component.mount()





def handle_route(ev=None):
    h = window.location.hash #or "#/"
    print(h)
    document['app'].clear()
    
    if h == "#/" or h == "":
        document['app'] <= html.H1("home")
    elif h.startswith("#/about"):
        document['app'] <= html.H1("sobre")
    else:
       
        document['app'] <= html.H1("404")
        document['app'] <= html.P(f"Rota {h} não encontrada")


handle_route()

window.addEventListener("hashchange", handle_route)
