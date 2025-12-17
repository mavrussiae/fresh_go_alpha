from django import forms
from django.utils import timezone
from datetime import date, timedelta
from .models import Order

class OrderCreateForm(forms.ModelForm):
    # Добавляем поля для даты и времени доставки
    delivery_date = forms.DateField(
        widget=forms.SelectDateWidget,
        label='Дата доставки'
    )
    
    delivery_time = forms.ChoiceField(
        choices=[
            ('09:00-12:00', '09:00 - 12:00'),
            ('12:00-15:00', '12:00 - 15:00'),
            ('15:00-18:00', '15:00 - 18:00'),
            ('18:00-21:00', '18:00 - 21:00'),
        ],
        label='Время доставки'
    )
    
    class Meta:
        model = Order
        fields = [
            'first_name', 'last_name', 'email', 
            'phone', 'address', 'comment',
            'delivery_date', 'delivery_time'
        ]
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'comment': forms.Textarea(attrs={'rows': 3}),
        }
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
            'email': 'Email',
            'phone': 'Телефон',
            'address': 'Адрес доставки',
            'comment': 'Комментарий к заказу',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Ограничиваем выбор даты доставки
        today = date.today()
        tomorrow = today + timedelta(days=1)
        max_date = today + timedelta(days=14)
        
        # Устанавливаем минимальную и максимальную дату
        self.fields['delivery_date'].widget.years = range(today.year, max_date.year + 1)
        self.fields['delivery_date'].widget.months = {
            1: 'Январь', 2: 'Февраль', 3: 'Март', 4: 'Апрель',
            5: 'Май', 6: 'Июнь', 7: 'Июль', 8: 'Август',
            9: 'Сентябрь', 10: 'Октябрь', 11: 'Ноябрь', 12: 'Декабрь'
        }
        
        # Устанавливаем завтрашнюю дату по умолчанию
        self.fields['delivery_date'].initial = tomorrow
    
    def clean_delivery_date(self):
        delivery_date = self.cleaned_data['delivery_date']
        today = date.today()
        
        if delivery_date <= today:
            raise forms.ValidationError('Дата доставки должна быть не раньше завтрашнего дня')
        
        if delivery_date > today + timedelta(days=14):
            raise forms.ValidationError('Доставка возможна только в течение 14 дней')
        
        return delivery_date