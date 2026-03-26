import random
import uuid
from datetime import datetime

def process_payment(booking):
    """Имитация обработки платежа"""
    # Имитация успешной оплаты
    booking.status = 'paid'
    booking.save()
    return True