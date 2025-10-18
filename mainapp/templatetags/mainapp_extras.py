from django.template import Library

register = Library()

@register.filter
def reverse_string(value):
    return value[::-1]

