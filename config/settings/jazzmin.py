JAZZMIN_SETTINGS = {
    # title of the window (Will default to current_admin_site.site_title if absent or None)
    "site_title": "Админпанель БАТГУ",

    # Title on the login screen (19 chars max) (defaults to current_admin_site.site_header if absent or None)
    "site_header": "Управление сайтом",

    # Title on the brand (19 chars max) (defaults to current_admin_site.site_header if absent or None)
    "site_brand": "Админ панель",

    # static to use for your site, must be present in static files, used for brand on top left
    # "site_logo": "logo/4148781.png",  # ← раскомментируй, если логотип в static/logo/4148781.png

    # static to use for your site, must be present in static files, used for login form logo (defaults to site_logo)
    # "login_logo": "logo/4148781.png",

    # static to use for login form in dark themes (defaults to login_logo)
    "login_logo_dark": None,

    # CSS classes that are applied to the logo above
    "site_logo_classes": "img-circle",

    # Relative path to a favicon for your site, will default to site_logo if absent (ideally 32x32 px)
    "site_icon": None,

    # Welcome text on the login screen
    "welcome_sign": "Welcome to the Admin",

    # Copyright on the footer
    "copyright": "GeekPro © 2025",

    # List of model admins to search from the search bar, search bar omitted if excluded
    "search_model": ["user.User"],

    # Field name on user model that contains avatar ImageField/URLField/Charfield or a callable that receives the user
    "user_avatar": None,

    ############
    # Top Menu #
    ############
    "topmenu_links": [
        {"name": "Главная", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"name": "Site", "url": "https://dezis-group.vercel.app/", "permissions": ["auth.view_user"]},
    ],

    #############
    # User Menu #
    #############
    "usermenu_links": [
        {"name": "Support", "url": "https://github.com/farridav/django-jazzmin/issues", "new_window": True},
        {"model": "auth.user"}
    ],

    #############
    # Side Menu #
    #############
    "show_sidebar": True,
    "navigation_expanded": True,

    "hide_apps": [],
    "hide_models": [],

    "order_with_respect_to": ["auth", "books", "books.author", "books.book"],

    "custom_links": {
        "books": [{
            "name": "Make Messages",
            "url": "make_messages",
            "icon": "fas fa-comments",
            "permissions": ["books.view_book"]
        }]
    },

    "icons": {
        "auth": "fas fa-users-cog",
        "auth.group": "fas fa-users",
        "auth.user": "fas fa-user",

        "content.docs": "fas fa-file-alt",
        "content.documents": "fas fa-file",
        "content.events": "fas fa-calendar",
        "content.news": "fas fa-newspaper",
        "content.aec_partners": "fas fa-handshake",
        "content.Facts_and_figures": "fas fa-chart-bar",
        "content.AEC_members": "fas fa-users",

        "about_company.History": "fas fa-history",
        "about_company.Value": "fas fa-heart",
        "about_company.About": "fas fa-info-circle",
        "about_company.Management": "fas fa-user-tie",

        "education.Videos": "fas fa-video",
        "education.Our_services": "fas fa-concierge-bell",
        "education.Education": "fas fa-graduation-cap",

        "support.FAQ": "fas fa-question-circle",
        "support.Footer": "fas fa-solid fa-download",
        "support.JoinRequest": "fas fa-comment",
    },

    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",

    "related_modal_active": False,

    "custom_css": None,
    "custom_js": None,
    "use_google_fonts_cdn": True,
    "show_ui_builder": True,

    "changeform_format": "horizontal_tabs",
    "changeform_format_overrides": {"auth.user": "collapsible", "auth.group": "vertical_tabs"}
}

JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-indigo",
    "accent": "accent-indigo",
    "navbar": "navbar-white navbar-light",
    "no_navbar_border": False,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": False,
    "sidebar": "sidebar-dark-indigo",
    "sidebar_nav_small_text": True,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": False,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    "theme": "litera",
    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-outline-primary",
        "secondary": "btn-outline-secondary",
        "info": "btn-outline-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success"
    },
    "actions_sticky_top": False
}