AUTHOR = "Pablo"
SITENAME = "Plaza Linux"
SITESUBTITLE = "Un Linux clásico, upstream y con copiloto local"
SITEURL = ""

PATH = "content"
TIMEZONE = "America/Asuncion"
DEFAULT_LANG = "es"
DEFAULT_DATE_FORMAT = "%d/%m/%Y"

# En desarrollo no se generan feeds
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

LINKS = (
    ("Debian", "https://www.debian.org/"),
    ("KDE", "https://kde.org/"),
    ("Calamares", "https://calamares.io/"),
)

SOCIAL = (
    ("GitHub", "https://github.com/plaza-linux"),
)

DEFAULT_PAGINATION = 10

# Las URLs quedan limpias: /por-que-plaza/
ARTICLE_URL = "{slug}/"
ARTICLE_SAVE_AS = "{slug}/index.html"
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"

RELATIVE_URLS = True

# Plantillas propias que extienden el tema por defecto (botón "Copiar" en el código)
THEME_TEMPLATES_OVERRIDES = ["overrides"]

# Logo y favicon, servidos desde la raíz del sitio
STATIC_PATHS = ["extra"]
EXTRA_PATH_METADATA = {
    "extra/favicon.ico": {"path": "favicon.ico"},
    "extra/plaza-logo.svg": {"path": "plaza-logo.svg"},
    "extra/apple-touch-icon.png": {"path": "apple-touch-icon.png"},
    "extra/plaza-logo-512.png": {"path": "plaza-logo-512.png"},
    "extra/webfinger.json": {"path": ".well-known/webfinger"},
    "extra/_headers": {"path": "_headers"},
}
