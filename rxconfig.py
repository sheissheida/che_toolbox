import reflex as rx

config = rx.Config(
    app_name="che_toolbox",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)