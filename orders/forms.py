from django import forms
from . models import Order

class Orderform(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['first_name','last_name','phone_number','email','adress_line_1','adress_line_2','country','state','city','order_note']