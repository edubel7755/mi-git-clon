import reflex as rx

def pillar_item(title_bold: str, title_normal: str, description: str, link_text: str, image_url: str, url: str = "#"):
    gh_blue = "#58a6ff"
    
    return rx.vstack(
        # --- PARTE SUPERIOR: TEXTO ---
        rx.vstack(
            rx.heading(
                rx.el.span(title_bold, color="white", font_weight="700"),
                rx.el.span(title_normal, color="#7d8590", font_weight="400"),
                font_size="1.1em",
                line_height="1.4",
            ),
            rx.text(
                description,
                color="#7d8590",
                font_size="0.9em",
                line_height="1.5",
            ),
            rx.el.a(
                rx.hstack(
                    rx.text(
                        link_text,
                        font_weight="600",
                        color=gh_blue,
                        font_size="0.9em",
                        position="relative",
                        text_decoration="none",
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
                        size=14,
                        color=gh_blue,
                        transition="transform 0.2s ease",
                    ),
                    spacing="1",
                    align="center",
                    _hover={
                        "& > svg": {"transform": "translateX(4px)"}
                    },
                ),
                href=url,
                target="_blank",
                text_decoration="none",
                display="inline-block",
            ),
            align="start",
            spacing="3",
            width="100%",
            padding="1.5em",
            min_height="180px",
        ),
        
        # --- PARTE INFERIOR: IMAGEN ---
        rx.box(
            rx.image(
                src=image_url,
                width="100%",
                height="auto",
                object_fit="contain",
                border_radius="8px 8px 0 0",
            ),
            width="100%",
            padding_x="1em",
            display="flex",
            align_items="flex_end",
            overflow="hidden",
        ),
        width="100%",
        spacing="0",
        border_right=["none", "none", "1px solid #30363d"],
        _last={"border_right": "none"},
    )

def security_pillars_section():
    return rx.center(
        rx.grid(
            pillar_item(
                "Security debt, solved. ",
                "Leverage security campaigns and Copilot Autofix to reduce application vulnerabilities.",
                "",
                "Learn about GitHub Code Security",
                "https://images.ctfassets.net/8aevphvgewt8/6WnLu9nlnemjCltZkd8lCi/b18034be25552e118a36f6617e1f84df/pillar-1-dd667a921f55.webp",
                url="https://github.com/security/advanced-security/code-security",
            ),
            pillar_item(
                "Dependencies you can depend on. ",
                "Update vulnerable dependencies with supported fixes for breaking changes.",
                "",
                "Learn about Dependabot",
                "https://images.ctfassets.net/8aevphvgewt8/1o2Eid4RQteCr6iZ7wVauW/3c04a760442c81036d98e70c0c986a8b/pillar-2-ff69e872920a.webp",
                url="https://github.com/security/advanced-security/software-supply-chain",
            ),
            pillar_item(
                "Your secrets, your business. ",
                "Detect, prevent, and remediate leaked secrets across your organization.",
                "",
                "Learn about GitHub Secret Protection",
                "https://images.ctfassets.net/8aevphvgewt8/3WaMDk5JuZzhaKfpRgibKz/c179c5841373ec1fd37c839bdb24a7b4/pillar-3-0a063e2daae2.webp",
                url="https://github.com/security/advanced-security/secret-protection",
            ),
            grid_template_columns=["1fr", "1fr", "1fr 1fr 1fr"],
            width="100%",
            max_width="1200px",
            background="#0d1117",
            border_top="1px solid #30363d",
            border_bottom="1px solid #30363d",
        ),
        width="100%",
        background="#0d1117",
    )