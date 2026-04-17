"""Custom template tags (branding without relying on context processors)."""
from django import template
from django.conf import settings

register = template.Library()


@register.simple_tag
def instance_owner_name():
    """Deployment owner from settings — always matches INSTANCE_OWNER_NAME / config."""
    return getattr(
        settings,
        'INSTANCE_OWNER_NAME',
        'Prabhat Kumar Manna')


@register.simple_tag
def product_name():
    return getattr(settings, 'PRODUCT_NAME', 'MAST')


@register.simple_tag
def product_tagline():
    return getattr(
        settings,
        'PRODUCT_TAGLINE',
        'Mobile App Security Testing')
