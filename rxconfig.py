import reflex as rx

config = rx.Config(
    app_name="reflex_practice",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)