from django.db import models
from django.utils.translation import gettext_lazy as _
from products.models import Product

class Cart(models.Model):
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, null=True, blank=True, verbose_name=_('user'))
    session_key = models.CharField(_('session key'), max_length=40, null=True, blank=True)
    created = models.DateTimeField(_('created'), auto_now_add=True)
    updated = models.DateTimeField(_('updated'), auto_now=True)
    
    class Meta:
        verbose_name = _('Cart')
        verbose_name_plural = _('Carts')
    
    def __str__(self):
        if self.user:
            return f'Cart of {self.user.username}'
        return f'Cart (session: {self.session_key})'
    
    def get_total_price(self):
        return sum(item.get_cost() for item in self.items.all())

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items', verbose_name=_('cart'))
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_('product'))
    quantity = models.PositiveIntegerField(_('quantity'), default=1)
    
    class Meta:
        verbose_name = _('Cart Item')
        verbose_name_plural = _('Cart Items')
        unique_together = [['cart', 'product']]
    
    def __str__(self):
        return f'{self.quantity} x {self.product.name}'
    
    def get_cost(self):
        return self.product.price * self.quantity