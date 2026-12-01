from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [('clinic', '0001_initial')]
    operations = [migrations.AlterField(model_name='profile', name='phone', field=models.CharField(max_length=24, verbose_name='Телефон'))]
