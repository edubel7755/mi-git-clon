import reflex as rx
from ..state.navbar_state import NavbarState

DROPDOWN_STYLES = """
.nav-item {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px;
    border-radius: 6px;
    text-decoration: none;
    color: #1f2328;
    width: 100%;
    transition: background-color 0.15s ease;
}
.nav-item:hover {
    background-color: #f6f8fa;
    text-decoration: none;
}
.nav-item .item-title {
    font-weight: 500;
    font-size: 14px;
    color: #1f2328;
    transition: color 0.15s ease;
}
.nav-item .item-desc {
    font-size: 12px;
    color: #636c76;
    transition: color 0.15s ease;
}
.nav-item .item-icon {
    transition: filter 0.15s ease;
}
.nav-item:hover .item-title, .nav-item:hover .item-desc {
    color: #0969da;
}
.nav-item:hover .item-icon {
    filter: invert(29%) sepia(98%) saturate(1234%) hue-rotate(199deg) brightness(97%) contrast(97%);
}
.simple-nav-item {
    display: flex;
    align-items: center;
    gap: 6px;
    padding: 6px 0;
    text-decoration: none;
    color: #1f2328;
    font-size: 14px;
    font-weight: 500;
    transition: color 0.15s ease;
}
.simple-nav-item:hover {
    color: #0969da;
    text-decoration: none;
}
.simple-nav-item .ext-icon {
    width: 12px;
    height: 12px;
    opacity: 0;
    transform: translateX(0px);
    transition: all 0.2s ease;
    filter: invert(29%) sepia(98%) saturate(1234%) hue-rotate(199deg) brightness(97%) contrast(97%);
}
.simple-nav-item:hover .ext-icon {
    opacity: 1;
    transform: translateX(3px);
}
.footer-link {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 12px 20px;
    background-color: #f6f8fa;
    text-decoration: none;
    color: #1f2328;
    font-weight: 500;
    font-size: 14px;
    width: 100%;
    transition: color 0.15s ease;
}
.footer-link:hover {
    color: #0969da;
    text-decoration: none;
}
"""

def item(title, desc, icon_path, url, is_new=False):
    return rx.el.a(
        rx.el.div(
            rx.el.img(src=icon_path, class_name="item-icon", style={"width": "20px", "height": "20px"}),
            style={"display": "flex", "align-items": "center", "justify-content": "center", "width": "32px", "height": "32px", "flex-shrink": "0"},
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(title, class_name="item-title"),
                rx.cond(is_new, rx.badge("New", variant="outline", color_scheme="blue", border_radius="10px", font_size="10px")),
                style={"display": "flex", "align-items": "center", "gap": "8px"},
            ),
            rx.el.span(desc, class_name="item-desc"),
            style={"display": "flex", "flex-direction": "column", "gap": "2px"},
        ),
        href=url,
        target="_blank",
        class_name="nav-item",
    )

def simple_item(text, url, has_icon=False):
    return rx.el.a(
        rx.el.span(text),
        rx.cond(has_icon, rx.el.img(src="/navbaricon/Extra.svg", class_name="ext-icon")),
        href=url,
        target="_blank",
        class_name="simple-nav-item",
    )

def dropdown_platform():
    return rx.cond(
        NavbarState.active_menu == "platform",
        rx.box(
            rx.el.style(DROPDOWN_STYLES),
            rx.vstack(
                rx.hstack(
                    rx.vstack(
                        rx.text("AI CODE CREATION", font_size="11px", font_weight="600", color="#636c76", letter_spacing="0.05em", margin_bottom="8px"),
                        item("GitHub Copilot", "Write better code with AI", "/navbaricon/gitcopilot_icon.svg", "https://github.com/features/copilot"),
                        item("GitHub Spark", "Build intelligent apps", "/navbaricon/gitspark_icon.svg", "https://github.com/features/spark"),
                        item("GitHub Models", "Manage prompts", "/navbaricon/githubModels_icon.svg", "https://github.com/features/models"),
                        item("MCP Registry", "Integrate tools", "/navbaricon/MCP_icon.svg", "https://github.com/mcp", is_new=True),
                        align="start", width="240px", spacing="1",
                    ),
                    rx.vstack(
                        rx.text("DEVELOPER WORKFLOWS", font_size="11px", font_weight="600", color="#636c76", letter_spacing="0.05em", margin_bottom="8px"),
                        item("Actions", "Automate workflows", "/navbaricon/actions_icon.svg", "https://github.com/features/actions"),
                        item("Codespaces", "Dev environments", "/navbaricon/codespaces_icon.svg", "https://github.com/features/codespaces"),
                        item("Issues", "Track work", "/navbaricon/issues_icon.svg", "https://github.com/features/issues"),
                        item("Code Review", "Review code", "/navbaricon/code_review.svg", "https://github.com/features/code-review"),
                        align="start", width="240px", spacing="1",
                    ),
                    rx.vstack(
                        rx.text("APPLICATION SECURITY", font_size="11px", font_weight="600", color="#636c76", letter_spacing="0.05em", margin_bottom="8px"),
                        item("Advanced Security", "Fix vulnerabilities", "/navbaricon/advancedsecurity_icon.svg", "https://github.com/features/security"),
                        item("Code security", "Secure code", "/navbaricon/codesecurity_icon.svg", "https://github.com/features/security/code"),
                        item("Secret protection", "Stop leaks", "/navbaricon/secretprotection_icon.svg", "https://github.com/features/security/secrets"),
                        align="start", width="240px", spacing="1",
                    ),
                    rx.box(width="1px", bg="#d0d7de", align_self="stretch", margin_x="10px"),
                    rx.vstack(
                        rx.text("EXPLORE", font_size="11px", font_weight="600", color="#636c76", letter_spacing="0.05em", margin_bottom="8px"),
                        simple_item("Why GitHub", "https://github.com/about"),
                        simple_item("Documentation", "https://docs.github.com", has_icon=True),
                        simple_item("Blog", "https://github.blog", has_icon=True),
                        simple_item("Changelog", "https://github.blog/changelog", has_icon=True),
                        simple_item("Marketplace", "https://github.com/marketplace"),
                        align="start", spacing="1",
                    ),
                    spacing="4", width="100%", align="start",
                ),
                rx.el.a(
                    rx.hstack(rx.el.span("View all features"), rx.el.span("→"), spacing="2"),
                    href="https://github.com/features", target="_blank", class_name="footer-link",
                ),
                spacing="0", width="100%",
            ),
            on_mouse_enter=NavbarState.set_menu("platform"),
            on_mouse_leave=NavbarState.close_menu,
            position="absolute", top="45px", left="0", bg="white", border="1px solid #d0d7de", border_radius="12px", padding="24px 0 0 24px", min_width="1000px", z_index="100", box_shadow="0px 8px 24px rgba(140, 149, 159, 0.2)", overflow="hidden",
            _before={"content": '""', "position": "absolute", "top": "-25px", "left": "0", "right": "0", "height": "25px"},
        ),
    )