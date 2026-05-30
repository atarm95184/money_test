from django.shortcuts import render
from .models import Record


def record_list(request):
    # 1. 去資料庫把所有的記帳紀錄拿出來
    all_records = Record.objects.all()

    # 2. 把資料打包，準備送給前端 HTML
    context = {"records": all_records}

    # 3. 渲染網頁並把資料帶過去
    return render(request, "records/record_list.html", context)


# Create your views here.
