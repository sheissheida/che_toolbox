import reflex as rx

class ReactorState(rx.State):
    k: float = 0.1
    reactor_data: list = []

    def set_k(self, value: list[float]):
        self.k = value[0]
        self.update_reactor()

    def update_reactor(self):
        from calculations.kinetics import solve_reactor_kinetics
        t, solution = solve_reactor_kinetics(k=self.k, time_max=50.0)

        self.reactor_data = [
            {"time": float(t[i]), "Ca": float(solution[i, 0]), "Cb": float(solution[i, 1])}
            for i in range(len(t))
        ]



def index() -> rx.Component:
    return rx.container(
        rx.vstack(
            rx.heading("Batch Reactor Kinetics Modeling Dashboard", size="8"),
            rx.text("Change the reaction rate constant (k) using the slider below:"),

            rx.hstack(
                rx.text(f"k = {ReactorState.k}"),
                rx.slider(
                    default_value=0.1,
                    min=0.01,
                    max=1.0,
                    step=0.01,
                    on_change=ReactorState.set_k,
                    width="85%",
                ),
                width="100%"
            ),

            rx.button("Calculate and update the chart", on_click=ReactorState.update_reactor),

            rx.recharts.line_chart(
                rx.recharts.line(data_key="Ca", stroke="blue", name="Reactant A"),
                rx.recharts.line(data_key="Cb", stroke="green", name="Product B"),
                data=ReactorState.reactor_data,
                height=300,
                width=600,
            ),
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )


app = rx.App()
app.add_page(index, on_load=ReactorState.update_reactor)

