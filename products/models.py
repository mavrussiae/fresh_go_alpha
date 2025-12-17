from django.db import models
from django.utils.translation import gettext_lazy as _
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(_('name'), max_length=100)
    slug = models.SlugField(_('slug'), unique=True)
    image = models.ImageField(_('image'), upload_to='category_images/', blank=True, null=True)
    description = models.TextField(_('description'), blank=True)
    ordering = models.IntegerField(_('ordering'), default=0)
    
    class Meta:
        verbose_name = _('Category')
        verbose_name_plural = _('Categories')
        ordering = ['ordering']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('products:category', args=[self.slug])

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products', verbose_name=_('category'))
    name = models.CharField(_('name'), max_length=255)
    slug = models.SlugField(_('slug'), unique=True)
    description = models.TextField(_('description'), blank=True)
    price = models.DecimalField(_('price'), max_digits=10, decimal_places=2)
    image = models.ImageField(_('image'), upload_to='product_images/')
    stock = models.PositiveIntegerField(_('stock'), default=0)
    available = models.BooleanField(_('available'), default=True)
    created = models.DateTimeField(_('created'), auto_now_add=True)
    updated = models.DateTimeField(_('updated'), auto_now=True)
    supplier = models.CharField(_('supplier'), max_length=100, blank=True)
    
    class Meta:
        verbose_name = _('Product')
        verbose_name_plural = _('Products')
        ordering = ['-created']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('products:detail', args=[self.category.slug, self.slug])
    
    def get_image_url(self):
        if self.image:
            return self.image.url
        return '/static/images/no-image.png'
    
    def get_image_url(self):
        if self.image and hasattr(self.image, 'url'):
            return self.image.url

class Review(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews', verbose_name=_('product'))
    user = models.ForeignKey('users.User', on_delete=models.CASCADE, verbose_name=_('user'))
    text = models.TextField(_('text'))
    rating = models.PositiveSmallIntegerField(_('rating'), default=5, choices=[(i, str(i)) for i in range(1, 6)])
    created = models.DateTimeField(_('created'), auto_now_add=True)
    updated = models.DateTimeField(_('updated'), auto_now=True)
    
    class Meta:
        verbose_name = _('Review')
        verbose_name_plural = _('Reviews')
        ordering = ['-created']
    
    def __str__(self):
        return f'Review by {self.user} for {self.product}'