from django.core.management.base import BaseCommand
from clinic.models import Service, Doctor
from django.contrib.auth.models import User
class Command(BaseCommand):
    help = 'Добавляет справочники услуг и врачей VetCare'
    def handle(self, *args, **kwargs):
        services = [('Первичный приём',1200,'Первичный осмотр, консультация и рекомендации.'),('Вакцинация',1800,'Плановая вакцинация и осмотр перед процедурой.'),('Осмотр',800,'Профилактический осмотр питомца.'),('Стоматология',2500,'Диагностика и уход за зубами.'),('Анализы',1500,'Лабораторная диагностика по назначению врача.')]
        for name,price,desc in services: Service.objects.get_or_create(name=name,defaults={'price':price,'description':desc})
        for name,specialty in [('Иванова А.С.','Терапевт'),('Смирнов Д.П.','Хирург'),('Петрова Е.В.','Ветеринар')]: Doctor.objects.get_or_create(name=name,defaults={'specialty':specialty})
        admin_user, created = User.objects.get_or_create(username='admin', defaults={'email':'admin@vetcare.local','first_name':'Администратор'})
        admin_user.set_password('1234')
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.save()
        self.stdout.write(self.style.SUCCESS('Справочники услуг и врачей готовы. Демо-администратор admin создан/проверен.'))
