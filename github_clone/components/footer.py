import reflex as rx

class LanguageState(rx.State):
    current_language: str = "English"
    
    @rx.event
    def set_language(self, lang: str):
        self.current_language = lang

def footer_link(text: str, url: str):
    return rx.link(
        text,
        href=url,
        is_external=True,
        color="#7d8590",
        font_size="0.9em",
        _hover={"color": "#58a6ff", "text_decoration": "underline"},
        padding_y="0.2em",
    )

def footer_column(title: str, links_data: list[dict]):
    return rx.vstack(
        rx.text(title, color="#7d8590", font_size="0.9em", font_weight="600"),
        rx.vstack(
            *[
                footer_link(item["name"], item["url"])
                for item in links_data
            ],
            spacing="1",
            align_items="start",
        ),
        align_items="start",
        spacing="4",
    )

def social_icon(icon_name: str, url: str):
    return rx.link(
        rx.image(
            src=f"/footerIcon/{icon_name}.svg",
            width="20px",
            height="20px",
            transition="all 0.2s ease-in-out",
            filter="invert(1) opacity(0.5)",
            _hover={
                "filter": "invert(1) opacity(1)",
                "transform": "scale(1.1)",
            },
        ),
        href=url,
        is_external=True,
    )

def footer():
    return rx.box(
        rx.grid(
            rx.vstack(
                rx.link(
                    rx.image(src="/footerIcon/githubName.svg", width="100px", margin_bottom="1em"),
                    href="https://github.com/",
                    is_external=True,
                ),
                rx.text(
                    "Subscribe to our developer newsletter",
                    color="white",
                    font_weight="600",
                    font_size="1em"
                ),
                rx.text(
                    "Get tips, technical guides, and best practices. Twice a month.",
                    color="#7d8590",
                    font_size="0.9em",
                ),
                rx.button(
                    "Subscribe",
                    on_click=rx.redirect("https://github.com/newsletter", is_external=True),
                    variant="outline",
                    border="1px solid #30363d",
                    color="white",
                    padding="1.2em 2em",
                    margin_top="1em",
                    cursor="pointer",
                    _hover={"border_color": "#7d8590", "background": "transparent"},
                ),
                align_items="start",
                spacing="2",
            ),
            footer_column("Platform", [
                {"name": "Features", "url": "https://github.com/features"},
                {"name": "Enterprise", "url": "https://github.com/enterprise"},
                {"name": "Copilot", "url": "https://github.com/features/copilot"},
                {"name": "AI", "url": "https://github.com/features/ai"},
                {"name": "Security", "url": "https://github.com/features/security"},
                {"name": "Pricing", "url": "https://github.com/pricing"},
                {"name": "Team", "url": "https://github.com/team"},
                {"name": "Resources", "url": "https://resources.github.com/"},
                {"name": "Roadmap", "url": "https://github.com/github/roadmap"},
                {"name": "Compare GitHub", "url": "https://github.com/resources/articles/devops-tools-comparison"},
            ]),
            footer_column("Ecosystem", [
                {"name": "Developer API", "url": "https://docs.github.com/es/integrations/concepts/about-building-integrations"},
                {"name": "Partners", "url": "https://partner.github.com/"},
                {"name": "Education", "url": "https://github.com/edu"},
                {"name": "GitHub CLI", "url": "https://cli.github.com/"},
                {"name": "GitHub Desktop", "url": "https://desktop.github.com/"},
                {"name": "GitHub Mobile", "url": "https://github.com/mobile"},
                {"name": "GitHub Marketplace", "url": "https://github.com/marketplace"},
                {"name": "MCP Registry", "url": "https://github.com/mcp"},
            ]),
            footer_column("Support", [
                {"name": "Docs", "url": "https://docs.github.com"},
                {"name": "Community Forum", "url": "https://github.com/orgs/community/discussions"},
                {"name": "Professional Services", "url": "https://services.github.com/"},
                {"name": "Premium Support", "url": "https://github.com/enterprise/premium-support"},
                {"name": "Skills", "url": "https://skills.github.com/"},
                {"name": "Status", "url": "https://www.githubstatus.com/"},
                {"name": "Contact GitHub", "url": "https://support.github.com/request/landing"},
            ]),
            footer_column("Company", [
                {"name": "About", "url": "https://github.com/about"},
                {"name": "Why GitHub", "url": "https://github.com/about/why-github"},
                {"name": "Customer stories", "url": "https://github.com/customer-stories"},
                {"name": "Blog", "url": "https://github.blog"},
                {"name": "The ReadME Project", "url": "https://github.com/readme"},
                {"name": "Careers", "url": "https://www.github.careers/careers-home"},
                {"name": "Newsroom", "url": "https://github.com/newsroom"},
                {"name": "Inclusion", "url": "https://github.com/about/diversity"},
                {"name": "Social Impact", "url": "https://socialimpact.github.com/"},
                {"name": "Shop", "url": "https://thegithubshop.com/"},
            ]),
            grid_template_columns=["1fr", "1.5fr 1fr 1fr 1fr 1fr"],
            width="100%",
            padding_x=["2em", "4em", "6em"],
            padding_y="5em",
            spacing="8",
        ),

        rx.box(
            rx.divider(border_color="#30363d"),
            rx.hstack(
                rx.hstack(
                    rx.text("© 2026 GitHub, Inc.", color="#7d8590", font_size="0.75em"),
                    footer_link("Terms", "https://docs.github.com/en/site-policy/github-terms/github-terms-of-service"),
                    footer_link("Privacy", "https://docs.github.com/en/site-policy/privacy-policies/github-privacy-statement"),
                    footer_link("(Updated 02/2024)", "https://github.com/github/site-policy/pull/582"),
                    footer_link("Sitemap", "https://github.com/sitemap"),
                    footer_link("What is Git?", "https://github.com/git-guides"),
                    footer_link("Manage cookies", "https://github.com/site-policy/privacy-policies/github-privacy-statement#cookies"),
                    footer_link("Do not share my personal information", "https://github.com/site-policy/privacy-policies/github-privacy-statement"),
                    spacing="4",
                    flex_wrap="wrap",
                ),
                rx.spacer(),
                rx.hstack(
                    social_icon("linkedin", "https://www.linkedin.com/company/github"),
                    social_icon("instagram", "https://www.instagram.com/github"),
                    social_icon("youtube", "https://www.youtube.com/github"),
                    social_icon("x", "https://x.com/github"),
                    social_icon("tiktok", "https://www.tiktok.com/@github"),
                    social_icon("twitch", "https://www.twitch.tv/github"),

                    # Icono GitHub
                    rx.link(
                        rx.image(
                            src="/giticon.svg",
                            width="20px",
                            height="20px",
                            transition="all 0.2s ease-in-out",
                            filter="invert(1) opacity(0.5)",
                            _hover={
                                "filter": "invert(1) opacity(1)",
                                "transform": "scale(1.1)",
                            }
                        ),
                        href="https://github.com/",
                        is_external=True,
                    ),

                    # Selector de idioma
                    rx.menu.root(
                        rx.menu.trigger(
                            rx.hstack(
                                rx.image(
                                    src="/footerIcon/languages.svg",
                                    width="18px",
                                    height="18px",
                                    transition="all 0.2s ease-in-out",
                                    filter="invert(1) opacity(0.5)",
                                    _hover={
                                        "filter": "invert(1) opacity(1)",
                                    },
                                ),
                                rx.text(
                                    LanguageState.current_language,
                                    color="#7d8590",
                                    font_size="0.85em",
                                    transition="color 0.2s ease-in-out",
                                    _hover={"color": "white"},
                                ),
                                rx.icon(tag="chevron_down", size=14, color="#7d8590"),
                                spacing="1",
                                cursor="pointer",
                                align_items="center",
                            ),
                        ),
                        rx.menu.content(
                            rx.menu.item("English", on_click=lambda: LanguageState.set_language("English")),
                            rx.menu.item("Português (Brasil)", on_click=lambda: LanguageState.set_language("Português (Brasil)")),
                            rx.menu.item("Español (América Latina)", on_click=lambda: LanguageState.set_language("Español (América Latina)")),
                            rx.menu.item("日本語", on_click=lambda: LanguageState.set_language("日本語")),
                            rx.menu.item("한국어", on_click=lambda: LanguageState.set_language("한국어")),
                            rx.menu.item("Français", on_click=lambda: LanguageState.set_language("Français")),
                            rx.menu.item("Deutsch", on_click=lambda: LanguageState.set_language("Deutsch")),
                            background="#0d1117",
                            border="1px solid #30363d",
                            color="white",
                            border_radius="8px",
                        ),
                    ),
                    spacing="4",
                    align_items="center",
                    margin_left="1em",
                ),
                width="100%",
                padding_y="2.5em",
            ),
            width="100%",
            padding_x=["2em", "4em", "6em"],
            background="#0d1117",
        ),
        width="100%",
        background="#0d1117",
    )

def index():
    return rx.vstack(
        rx.spacer(),
        footer(),
        width="100%",
        min_height="100vh",
        background="#0d1117",
    )