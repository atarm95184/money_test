from django.db import models

# records/models.py
from django.db import models


class Record(models.Model):
    # 1. 定義「收入」或「支出」的選項
    CATEGORY_CHOICES = [
        ("expense", "支出"),
        ("income", "收入"),
    ]

    # 2. 欄位設計
    title = models.CharField(max_length=100, verbose_name="項目名稱")
    amount = models.IntegerField(verbose_name="金額")
    category = models.CharField(
        max_length=10, choices=CATEGORY_CHOICES, default="expense", verbose_name="類別"
    )
    date = models.DateField(verbose_name="消費日期")
    description = models.TextField(blank=True, null=True, verbose_name="備註（可不填）")

    # 3. 讓後台顯示資料時，直接顯示項目的名字，而不是顯示 Record Object
    def __str__(self):
        return f"[{self.get_category_display()}] {self.title} - ${self.amount}"
