from django.urls import path
from . import views

urlpatterns = [
    # 當網址是空白（首頁）時，交給 views.py 裡的 record_list 函式處理
    path("", views.record_list, name="record_list"),
]
