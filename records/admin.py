# records/admin.py
from django.contrib import admin
from .models import Record

# 把我們寫的 Record 類別註冊進後台
admin.site.register(Record)
