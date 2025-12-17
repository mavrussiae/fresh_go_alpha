from django.db import models
from django.utils.translation import gettext_lazy as _
from products.models import Product

class Order(models.Model):
    STATUS_NEW = 'NEW'
    STATUS_CONFIRMED = 'CONFIRMED'
    STATUS_ASSEMBLY = 'ASSEMBLY'
    STATUS_DELIVERY = 'DELIVERY'
    STATUS_DELIVERED = 'DELIVERED'
    STATUS_CANCELLED = 'CANCELLED'
    
    STATUS_CHOICES = [
        (STATUS_NEW, _('New')),
        (STATUS_CONFIRMED, _('Confirmed')),
        (STATUS_ASSEMBLY, _('In assembly')),
        (STATUS_DELIVERY, _('In delivery')),
        (STATUS_DELIVERED, _('Delivered')),
        (STATUS_CANCELLED, _('Cancelled')),
    ]
    
    user = models.ForeignKey('users.User', on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('user'))
    first_name = models.CharField(_('first name'), max_length=50)
    last_name = models.CharField(_('last name'), max_length=50)
    phone = models.CharField(_('phone'), max_length=20)
    email = models.EmailField(_('email'))
    address = models.TextField(_('address'))
    comment = models.TextField(_('comment'), blank=True)
    status = models.CharField(_('status'), max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    total_cost = models.DecimalField(_('total cost'), max_digits=10, decimal_places=2, default=0)
    created = models.DateTimeField(_('created'), auto_now_add=True)
    updated = models.DateTimeField(_('updated'), auto_now=True)
    delivery_date = models.DateField(_('delivery date'))
    delivery_time = models.CharField(_('delivery time'), max_length=50)
    
    class Meta:
        verbose_name = _('Order')
        verbose_name_plural = _('Orders')
        ordering = ['-created']
    
    def __str__(self):
        return f'Order #{self.id} from {self.created.strftime("%d.%m.%Y")}'
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

    def get_status_percentage(self):
        status_map = {
            'NEW': 20,
            'CONFIRMED': 40,
            'ASSEMBLY': 60,
            'DELIVERY': 80,
            'DELIVERED': 100,
            'CANCELLED': 0,
        }
        return status_map.get(self.status, 0)

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items', verbose_name=_('order'))
    product = models.ForeignKey(Product, on_delete=models.PROTECT, verbose_name=_('product'))
    price = models.DecimalField(_('price'), max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(_('quantity'), default=1)
    
    class Meta:
        verbose_name = _('Order Item')
        verbose_name_plural = _('Order Items')
    
    def __str__(self):
        return f'{self.quantity} x {self.product.name}'
    
    def get_cost(self):
        return self.price * self.quantity