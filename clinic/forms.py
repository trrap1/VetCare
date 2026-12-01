import re
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Pet, Appointment, Review

class RegistrationForm(UserCreationForm):
    first_name = forms.CharField(label='ФИО', max_length=150)
    email = forms.EmailField(label='Email')
    phone = forms.CharField(label='Телефон', help_text='Например: +7 999 123-45-67', widget=forms.TextInput(attrs={'placeholder': '+7 999 123-45-67', 'autocomplete': 'tel'}))
    class Meta:
        model = User
        fields = ['username','first_name','email','password1','password2']
    def clean_username(self):
        value = self.cleaned_data['username']
        if len(value) < 6 or not re.fullmatch(r'[A-Za-z0-9]+', value):
            raise forms.ValidationError('Логин: минимум 6 символов, только латиница и цифры.')
        return value
    def clean_phone(self):
        value = self.cleaned_data['phone'].strip()
        digits = re.sub(r'\D', '', value)
        if len(digits) == 11 and digits[0] in ('7', '8'):
            digits = '7' + digits[1:]
        elif len(digits) == 10:
            digits = '7' + digits
        else:
            raise forms.ValidationError('Введите российский номер телефона, например +7 999 123-45-67.')
        if digits[0] != '7' or len(digits) != 11:
            raise forms.ValidationError('Введите российский номер телефона, например +7 999 123-45-67.')
        return f'+7 ({digits[1:4]}) {digits[4:7]}-{digits[7:9]}-{digits[9:11]}'
    def clean_email(self):
        value = self.cleaned_data['email']
        if User.objects.filter(email__iexact=value).exists(): raise forms.ValidationError('Этот email уже используется.')
        return value

class PetForm(forms.ModelForm):
    class Meta:
        model = Pet
        fields = ['name','kind','breed','birth_date','sex','notes']
        widgets = {'birth_date':forms.DateInput(attrs={'type':'date'}),'notes':forms.Textarea(attrs={'rows':3})}

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['pet','service','doctor','date','time','payment']
        widgets = {'date':forms.DateInput(attrs={'type':'date'}),'time':forms.TimeInput(attrs={'type':'time'})}
    def __init__(self, user, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['pet'].queryset = Pet.objects.filter(owner=user)

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating','comment']
        widgets = {'rating':forms.Select(choices=[(i,i) for i in range(1,6)]),'comment':forms.Textarea(attrs={'rows':4})}
