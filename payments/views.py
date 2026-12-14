from django.shortcuts import render
import time
from django.http import HttpResponse


def process_payment(request):
    time.sleep(2)

    return HttpResponse(
        "<h1>Payments App</h1>"
        "<p>ชำระเงินสำเร็จ!</p>"
        "<p>สร้าง QR Code และส่งอีเมลตั๋วเรียบร้อยแล้ว</p>"
    )
