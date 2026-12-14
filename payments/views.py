import time
from django.shortcuts import render


def process_payment(request):
# จํา ลองการทํา งานที่ใช้เวลานาน (เช่น สร้างรูป QR Code + ส่งอีเมลตั๋ว)
    time.sleep(2)
    return render(request, "payments/checkout.html")