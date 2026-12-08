from .models import Shop


def account_context(request):
    user = request.user
    is_shopkeeper = bool(user.is_authenticated and Shop.objects.filter(owner=user, active=True).exists())
    return {'is_shopkeeper': is_shopkeeper}
