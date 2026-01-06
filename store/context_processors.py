from .models import Category

def categories_processor(req):
    return {
        'categories': Category.objects.all()
    }


def cart_count_processor(request):
    cart = request.session.get('cart', {})
    total_items = sum(item['qty'] for item in cart.values())
    return {'cart_count': total_items}
