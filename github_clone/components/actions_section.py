import reflex as rx
from github_clone.state.accordion_state import AccordionState

ITEMS = [
    (
        "Automate your path to production",
        "Ship faster with secure, reliable CI/CD.",
        "Explore GitHub Actions",
        "https://github.com/features/actions",
    ),
    (
        "Code instantly from anywhere",
        "Code in a full VS Code environment from any device.",
        "Explore GitHub Codespaces",
        "https://github.com/features/codespaces",
    ),
    (
        "Keep momentum on the go",
        "Manage notifications, review code, and merge PRs from your phone.",
        "Explore GitHub Mobile",
        "https://github.com/mobile",
    ),
    (
        "Shape your toolchain",
        "Use your favorite tools with GitHub's open ecosystem.",
        "Explore Integrations",
        "https://github.com/marketplace",
    ),
]

def accordion_item(title: str, description: str, link_text: str, url: str, item_index: int):
    is_open = AccordionState.selected_index == item_index

    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(
                    title,
                    font_size="1.1em",
                    color=rx.cond(is_open, "white", "#7d8590"),
                    font_weight="600",
                    transition="color 0.3s ease",
                ),
                rx.spacer(),
                rx.icon(
                    tag=rx.cond(is_open, "minus", "plus"),
                    color=rx.cond(is_open, "white", "#7d8590"),
                    size=20,
                ),
                width="100%",
                padding_y="1.5em",
                cursor="pointer",
                on_click=AccordionState.set_index(item_index),
                _hover={"& > p": {"color": "white"}},
            ),
            rx.cond(
                is_open,
                rx.box(
                    rx.text(
                        description,
                        color="#7d8590",
                        font_size="1em",
                        margin_bottom="1em",
                        line_height="1.5",
                    ),
                    rx.el.a(
                        rx.hstack(
                            rx.text(
                                link_text,
                                font_weight="600",
                                color="#58a6ff",
                                position="relative",
                                _after={
                                    "content": '""',
                                    "position": "absolute",
                                    "width": "100%",
                                    "height": "2px",
                                    "bottom": "-2px",
                                    "left": "0",
                                    "background_color": "#58a6ff",
                                    "transform": "scaleX(0)",
                                    "transition": "transform 0.3s ease",
                                },
                                _hover={"_after": {"transform": "scaleX(1)"}},
                            ),
                            rx.icon(
                                tag="chevron_right",
                                size=18,
                                color="#58a6ff",
                            ),
                            spacing="1",
                            align="center",
                            margin_bottom="2em",
                            _hover={"& > svg": {"transform": "translateX(4px)"}},
                        ),
                        href=url,
                        target="_blank",
                        text_decoration="none",
                    ),
                    width="100%",
                ),
            ),
            width="100%",
            spacing="0",
        ),
        border_bottom="1px solid #30363d",
        width="100%",
    )

def actions_section():
    return rx.box(
        rx.box(
            rx.vstack(
                rx.heading(
                    "Automate your path to production",
                    font_size=["1.8em", "2.2em", "2.8em"],
                    font_weight="800",
                    color="white",
                    margin_bottom="1em",
                    letter_spacing="-0.02em",
                ),
                *[
                    accordion_item(title, desc, link, url, i)
                    for i, (title, desc, link, url) in enumerate(ITEMS)
                ],
                width="100%",
                align="start",
                padding=["1.5em", "2em", "4em"],
            ),
            rx.center(
                rx.image(
                    src=AccordionState.current_image,
                    width="100%",
                    max_width="600px",
                    border_radius="12px",
                    box_shadow="0 0 80px -20px rgba(151, 71, 255, 0.3)",
                    transition="all 0.4s ease-in-out",
                ),
                width="100%",
                height="100%",
                min_height=["400px", "500px"],
                padding=["1em", "2em", "4em"],
                background="radial-gradient(circle at center, #161b22 0%, #0d1117 100%)",
            ),
            display="grid",
            grid_template_columns=["1fr", "1fr", "1fr 1fr"],
            width="100%",
            border_top="1px solid #30363d",
            align_items="center",
        ),
        width="100%",
        background="#0d1117",
    )