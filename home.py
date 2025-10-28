from singular import (
    Component,
    Button,
    View
)

class Home(Component):
    def __init__(self, selector="app"):
        super().__init__()
        self.state = {"count": 0}

    def increment(self):
        self.set_state({"count": self.state["count"] + 1})
        print("compoenete atualizado pelo python")
        

    def render(self):
        num = self.state["count"]
        return View(
            Button(f"contar {num}", on_click=self.increment),
        )











