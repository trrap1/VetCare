from django.contrib import admin
from .models import Pet, Service, Doctor, Appointment, Review, Profile
admin.site.register([Pet, Service, Doctor, Appointment, Review, Profile])
