from django import template

register = template.Library()


@register.filter
def currency_bg(value):
    if value is None:
        return "0.00 €"

    try:
        return f"{value:.2f} €"
    except (TypeError, ValueError):
        return value