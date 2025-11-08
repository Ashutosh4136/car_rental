from django import template
register = template.Library()

@register.filter
def stars(rating):
    if not rating:
        return "☆☆☆☆☆"
    rating = round(rating)
    return "★" * rating + "☆" * (5 - rating)
