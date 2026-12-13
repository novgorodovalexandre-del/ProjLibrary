from django import template

register = template.Library()

@register.filter
def format_price(value):
    """Форматирует число в вид: 1 250.50 ₽"""
    try:
        # Заменяем запятую на пробел для красивого разделения тысяч
        return f"{float(value):,.2f} ₽".replace(',', ' ')
    except (ValueError, TypeError):
        return value