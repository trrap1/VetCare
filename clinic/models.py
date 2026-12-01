from django.conf import settings
from django.db import models

class Pet(models.Model):
    KIND_CHOICES = [('dog','Собака'),('cat','Кошка'),('other','Другое')]
    SEX_CHOICES = [('male','Мужской'),('female','Женский')]
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='pets')
    name = models.CharField('Кличка', max_length=80)
    kind = models.CharField('Вид', max_length=12, choices=KIND_CHOICES)
    breed = models.CharField('Порода', max_length=100, blank=True)
    birth_date = models.DateField('Дата рождения', null=True, blank=True)
    sex = models.CharField('Пол', max_length=8, choices=SEX_CHOICES)
    notes = models.TextField('Комментарий владельца', blank=True)
    def __str__(self): return f'{self.name} ({self.owner.username})'

class Service(models.Model):
    name = models.CharField('Услуга', max_length=100, unique=True)
    price = models.DecimalField('Цена', max_digits=9, decimal_places=2, default=0)
    description = models.TextField(blank=True)
    def __str__(self): return self.name

class Doctor(models.Model):
    name = models.CharField('Врач', max_length=100, unique=True)
    specialty = models.CharField('Специализация', max_length=120, blank=True)
    def __str__(self): return self.name

class Appointment(models.Model):
    STATUS_CHOICES = [('new','Новая'),('confirmed','Подтверждена'),('completed','Приём завершён'),('cancelled','Отменена')]
    PAYMENT_CHOICES = [('cash','Наличными'),('card','Банковской картой'),('sbp','СБП')]
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='appointments')
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    doctor = models.ForeignKey(Doctor, on_delete=models.PROTECT)
    date = models.DateField()
    time = models.TimeField()
    payment = models.CharField(max_length=10, choices=PAYMENT_CHOICES)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'{self.pet.name} — {self.date} {self.time}'

class Review(models.Model):
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE, related_name='review')
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return f'Отзыв {self.rating}/5: {self.appointment}'

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField('Телефон', max_length=24)
    def __str__(self): return self.user.username
