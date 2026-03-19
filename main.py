from fasthtml.common import *

app, rt = fast_app()

count = 0


def counter_display():
    return Div(
        P(f"Count: {count}", style="font-size: 2rem; margin: 1rem 0;"),
        Button("-", hx_post="/decrement", hx_target="#counter", hx_swap="outerHTML", style="font-size: 1.5rem; margin-right: 0.5rem;"),
        Button("+", hx_post="/increment", hx_target="#counter", hx_swap="outerHTML", style="font-size: 1.5rem;"),
        id="counter",
    )


@rt("/")
def get():
    return Titled("Counter", counter_display())


@rt("/increment", methods=["POST"])
def increment():
    global count
    count += 1
    return counter_display()


@rt("/decrement", methods=["POST"])
def decrement():
    global count
    count -= 1
    return counter_display()


serve()
