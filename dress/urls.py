from django.urls import path
from dress.views import *
app_name='something'
urlpatterns=[
    path('lehanga',lehanga,name='lehanga'),
]