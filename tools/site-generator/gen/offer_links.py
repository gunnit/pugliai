"""Lead destinations and offer metadata used by the bilingual pages."""
from urllib.parse import urlencode

from .site import offer


def enquiry_url(lang, topic, plan=None, request=None, *, task=None):
    """Keep the selection visible and editable on the contact form."""
    path = 'contatti.html' if lang == 'it' else 'contact.html'
    params = {'interesse': topic}
    if plan:
        params['piano'] = plan
    if request:
        params['richiesta'] = request
    if task:
        params['caso'] = task
    return f'{path}?{urlencode(params)}#richiesta'


def minimum_offer(name, price, unit=None):
    """A starting price is neither a fixed price nor an upper bound."""
    spec = {'@type': 'PriceSpecification', 'minPrice': str(price), 'priceCurrency': 'EUR'}
    if unit:
        spec.update({'@type': 'UnitPriceSpecification', 'unitText': unit})
    return {'@type': 'Offer', 'name': name, 'priceSpecification': spec}


def tier_offers(fixed, starting=None, unit=None):
    """Represent each published tier separately, omitting quote-only prices."""
    tiers = [dict(offer(price=price, unit=unit), name=name) for name, price in fixed]
    if starting:
        tiers.append(minimum_offer(*starting, unit=unit))
    return tiers
