import reflex as rx
from .pages.index import index

app = rx.App()
app.add_page(
    index,
    route="/",
    title="GitHub · Change is constant. GitHub keeps you ahead.",
)