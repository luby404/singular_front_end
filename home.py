from singular import Button, Component

class Home(Component):
    def __init__(self, selector="app"):
        super().__init__()
        self.state = {"count": 0}

    def increment(self, ev):
        self.set_state({"count": self.state["count"] + 1})
        print("oi")

    def render(self):
        num = self.state["count"]
        return Button(f"contar {num}", on_click=self.increment)











