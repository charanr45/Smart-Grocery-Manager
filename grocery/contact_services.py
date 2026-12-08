import os
import re
from urllib.parse import quote


def normalize_phone_number(value):
    """Normalize a phone number to E.164-style output while preserving India support."""
    if value is None:
        return ''

    cleaned = str(value).strip()
    if not cleaned:
        return ''

    digits = re.sub(r'\D', '', cleaned)
    if not digits:
        return ''

    if cleaned.startswith('+'):
        digits = re.sub(r'\D', '', cleaned[1:])
        if len(digits) == 10:
            return f'+91{digits}'
        if len(digits) > 7:
            return f'+{digits}'
        return ''

    if len(digits) == 10:
        return f'+91{digits}'
    if len(digits) == 11 and digits.startswith('0'):
        return f'+91{digits[1:]}'
    if len(digits) >= 12 and digits.startswith('91'):
        return f'+{digits}'
    if len(digits) >= 8:
        return f'+{digits}'
    return ''


def is_valid_phone_number(value):
    normalized = normalize_phone_number(value)
    if not normalized:
        return False
    return bool(re.fullmatch(r'^\+[1-9]\d{7,14}$', normalized))


def build_order_message(order_group, shop=None):
    """Generate a message from current database data instead of trusting frontend values."""
    item_lines = []
    for item in order_group.items.select_related('shopping_list_item').all():
        item_lines.append(f'{item.item_name} - {item.quantity} {item.unit}')

    if not item_lines:
        item_lines.append('No items listed.')

    total_items = order_group.items.count()
    shop_line = 'Price to be confirmed by the shop.'
    if shop and getattr(shop, 'phone_number', None):
        shop_line = f'Selected Shop: {shop.name}'

    message = (
        'Hello,\n\n'
        'I would like to place a grocery order.\n\n'
        f'Order: #{order_group.pk}\n\n'
        'Items:\n'
        f'{chr(10).join(item_lines)}\n\n'
        f'Total Quantity/Items: {total_items} item{"s" if total_items != 1 else ""}\n\n'
        f'{shop_line}\n\n'
        'Please confirm availability and order details.\n\n'
        'Thank you.'
    )
    return message


def build_whatsapp_deep_link(phone_number, message):
    normalized = normalize_phone_number(phone_number)
    if not normalized:
        return ''
    encoded_message = quote(message)
    return f'https://wa.me/{normalized[1:]}?text={encoded_message}'


def whatsapp_is_configured():
    return bool(
        os.getenv('WHATSAPP_API_TOKEN')
        and os.getenv('WHATSAPP_PHONE_NUMBER_ID')
    )


def sms_is_configured():
    return bool(os.getenv('SMS_PROVIDER_API_KEY') or os.getenv('SMS_SENDER_ID'))


def send_whatsapp_message(phone_number, message):
    normalized = normalize_phone_number(phone_number)
    if not whatsapp_is_configured():
        return {
            'success': False,
            'status': 'not_configured',
            'message': 'WhatsApp service is not configured.',
        }

    payload = {
        'messaging_product': 'whatsapp',
        'to': normalized,
        'type': 'text',
        'text': {'body': message},
    }

    try:
        import requests

        response = requests.post(
            f"https://graph.facebook.com/v19.0/{os.getenv('WHATSAPP_PHONE_NUMBER_ID')}/messages",
            headers={
                'Authorization': f"Bearer {os.getenv('WHATSAPP_API_TOKEN')}",
                'Content-Type': 'application/json',
            },
            json=payload,
            timeout=20,
        )
        response.raise_for_status()
        body = response.json()
        message_id = body.get('messages', [{}])[0].get('id')
        return {
            'success': True,
            'status': 'sent',
            'provider_message_id': message_id,
            'message': 'WhatsApp message sent.',
        }
    except Exception as exc:
        return {
            'success': False,
            'status': 'failed',
            'message': f'WhatsApp message could not be sent. Please try again. ({exc})',
        }


def send_sms_message(phone_number, message):
    normalized = normalize_phone_number(phone_number)
    if not sms_is_configured():
        return {
            'success': False,
            'status': 'not_configured',
            'message': 'SMS service is not configured.',
        }

    try:
        import requests

        payload = {
            'to': normalized,
            'message': message,
            'from': os.getenv('SMS_SENDER_ID', ''),
            'api_key': os.getenv('SMS_PROVIDER_API_KEY', ''),
        }
        response = requests.post(
            'https://api.example-sms-provider.com/send',
            json=payload,
            timeout=20,
        )
        response.raise_for_status()
        body = response.json()
        return {
            'success': bool(body.get('success', True)),
            'status': 'sent' if body.get('success', True) else 'failed',
            'provider_message_id': body.get('id') or body.get('message_id'),
            'message': 'SMS message sent.' if body.get('success', True) else 'SMS could not be sent. Please try again.',
        }
    except Exception as exc:
        return {
            'success': False,
            'status': 'failed',
            'message': f'SMS could not be sent. Please try again. ({exc})',
        }
