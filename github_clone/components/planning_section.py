import reflex as rx
from github_clone.state.accordion2_state import Accordion2State

PLANNING_ITEMS = [
    (
        "Keep track of your tasks",
        "Create issues and manage projects with tools that adapt to your code.",
        "Explore GitHub Issues",
        "https://github.com/features/issues",
    ),
    (
        "Share ideas and ask questions",
        "Host discussions to share ideas, ask questions, and collaborate with your community.",
        "Explore GitHub Discussions",
        "https://github.com/features/discussions",
    ),
    (
        "Review code changes together",
        "Write better code with pull requests and code review tools.",
        "Explore Code Reviews",
        "https://github.com/features/code-review",
    ),
    (
        "Fund open source projects",
        "Support the open source projects your team depends on with GitHub Sponsors.",
        "Explore GitHub Sponsors",
        "https://github.com/open-source/sponsors",
    ),
]

def gh_interactive_link(text: str, href: str = "#"):
    gh_blue = "#58a6ff"
    
    return rx.el.a(
        rx.hstack(
            rx.text(
                text,
                font_weight="600",
                color=gh_blue,
                position="relative",
                text_decoration="none",
                transition="color 0.2s ease",
                _after={
                    "content": '""',
                    "position": "absolute",
                    "width": "100%",
                    "height": "2px",
                    "bottom": "-2px",
                    "left": "0",
                    "background_color": gh_blue,
                    "transform": "scaleX(0)",
                    "transform_origin": "left",
                    "transition": "transform 0.3s ease-in-out",
                },
                _hover={"_after": {"transform": "scaleX(1)"}},
            ),
            rx.icon(
                tag="chevron_right",
                size=18,
                color=gh_blue,
                transition="transform 0.2s ease",
            ),
            spacing="1",
            align="center",
            _hover={"& > svg": {"transform": "translateX(4px)"}},
        ),
        href=href,
        target="_blank",
        text_decoration="none",
        display="inline-block",
    )

def accordion2_item(title: str, description: str, link_text: str, url: str, item_index: int):
    is_open = Accordion2State.selected_index == item_index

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
                    transition="transform 0.3s",
                ),
                width="100%",
                padding_y="1.5em",
                cursor="pointer",
                on_click=lambda: Accordion2State.set_index(item_index),  # type: ignore
            ),
            rx.cond(
                is_open,
                rx.vstack(
                    rx.text(description, color="#7d8590", font_size="1em", margin_bottom="1em"),
                    gh_interactive_link(link_text, href=url),
                    align_items="start",
                    width="100%",
                    padding_bottom="2em",
                ),
            ),
            width="100%",
            spacing="0",
        ),
        border_bottom="1px solid #30363d",
        width="100%",
    )

def planning_section():
    return rx.box(
        # --- BLOQUE SUPERIOR ---
        rx.grid(
            rx.vstack(
                rx.text(
                    "Plan with clarity. ",
                    rx.el.span("Organize everything from high-level roadmaps to everyday tasks.", color="#7d8590"),
                    color="white",
                    font_size="1.5em",
                    font_weight="500",
                    line_height="1.4",
                ),
                rx.box(
                    gh_interactive_link("Explore GitHub Projects", href="https://github.com/features/issues"),
                    margin_top="1.5em",
                ),
                align_items="start",
                padding=["2em", "4em"],
            ),
            rx.vstack(
                rx.icon(tag="quote", color="#3fb950", size=30),
                rx.text(
                    "It helps us onboard new software engineers and get them productive right away. We have all our source code, issues, and pull requests in one place...",
                    color="white",
                    font_size="1.1em",
                    font_style="italic",
                    line_height="1.6",
                ),
                rx.vstack(
                    rx.text("Fabian Faulhaber", color="white", font_weight="600"),
                    rx.text("Application manager at Mercedes-Benz", color="#7d8590", font_size="0.9em"),
                    align_items="start",
                    spacing="0",
                ),
                align_items="start",
                spacing="6",
                padding=["2em", "4em"],
                border_left=["none", "none", "1px solid #30363d"],
            ),
            grid_template_columns=["1fr", "1fr", "1fr 1fr"],
            width="100%",
            border_top="1px solid #30363d",
        ),

        # --- BLOQUE INFERIOR: Acordeón ---
        rx.grid(
            rx.vstack(
                *[
                    accordion2_item(title, desc, link, url, i)
                    for i, (title, desc, link, url) in enumerate(PLANNING_ITEMS)
                ],
                width="100%",
                align_items="start",
                padding=["1.5em", "2em", "4em"],
            ),
            rx.center(
                rx.image(
                    src=Accordion2State.current_image,
                    width="100%",
                    max_width="560px",
                    border_radius="12px",
                    box_shadow="0 0 80px -20px rgba(163, 113, 247, 0.4)",
                    transition="all 0.4s ease-in-out",
                ),
                width="100%",
                padding=["1em", "2em", "3em"],
                background="linear-gradient(135deg, #161b22 0%, #0d1117 100%)",
            ),
            grid_template_columns=["1fr", "1fr", "1fr 1fr"],
            width="100%",
            border_top="1px solid #30363d",
        ),
        width="100%",
        background="#0d1117",
    )