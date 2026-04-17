"""Template context processors."""
from django.conf import settings


def instance_branding(request):
    """Expose deployment owner and product name to all templates."""
    return {
        'instance_owner': getattr(
            settings,
            'INSTANCE_OWNER_NAME',
            'Prabhat Kumar Manna'),
        'product_name': getattr(settings, 'PRODUCT_NAME', 'MAST'),
        'product_tagline': getattr(
            settings,
            'PRODUCT_TAGLINE',
            'Mobile App Security Testing'),
    }
