from django import template

register = template.Library()


@register.filter(name='trim')
def trim(value, chars):
    return value.strip(chars)
