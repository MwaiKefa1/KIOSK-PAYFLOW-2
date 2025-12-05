from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from decimal import Decimal
import json

from .forms import PaymentForm
from .models import WaterPayment
from .daraja import mpesa_client


PRICE_PER_LITER = Decimal('2.00')


def home(request):
    form = PaymentForm()
    context = {
        'form': form,
        'price_per_liter': PRICE_PER_LITER,
    }
    return render(request, 'payments/home.html', context)


@require_POST
def initiate_payment(request):
    form = PaymentForm(request.POST)
    
    if not form.is_valid():
        errors = {field: errors[0] for field, errors in form.errors.items()}
        return JsonResponse({
            'success': False,
            'errors': errors
        }, status=400)
    
    phone = form.cleaned_data['phone']
    liters = form.cleaned_data['liters']
    amount = liters * PRICE_PER_LITER
    
    payment = WaterPayment.objects.create(
        phone=phone,
        liters=liters,
        amount=amount,
        status='pending'
    )
    
    result = mpesa_client.stk_push(
        phone_number=phone,
        amount=int(amount),
        account_reference=f"Water-{payment.id}",
        transaction_desc=f"Payment for {liters}L water"
    )
    
    if result['success']:
        payment.checkout_request_id = result.get('checkout_request_id')
        payment.save()
        
        return JsonResponse({
            'success': True,
            'message': 'STK Push sent! Check your phone.',
            'payment_id': payment.id,
            'amount': str(amount),
            'liters': str(liters)
        })
    else:
        payment.status = 'failed'
        payment.save()
        
        return JsonResponse({
            'success': False,
            'error': result.get('error', 'Payment initiation failed')
        }, status=400)


@csrf_exempt
def mpesa_callback(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            stk_callback = data.get('Body', {}).get('stkCallback', {})
            checkout_request_id = stk_callback.get('CheckoutRequestID')
            result_code = stk_callback.get('ResultCode')
            
            if checkout_request_id:
                try:
                    payment = WaterPayment.objects.get(
                        checkout_request_id=checkout_request_id
                    )
                    
                    if result_code == 0:
                        callback_metadata = stk_callback.get('CallbackMetadata', {}).get('Item', [])
                        
                        for item in callback_metadata:
                            if item.get('Name') == 'MpesaReceiptNumber':
                                payment.mpesa_ref = item.get('Value')
                                break
                        
                        payment.status = 'completed'
                    else:
                        payment.status = 'failed'
                    
                    payment.save()
                    
                except WaterPayment.DoesNotExist:
                    pass
            
            return JsonResponse({'ResultCode': 0, 'ResultDesc': 'Accepted'})
            
        except json.JSONDecodeError:
            return JsonResponse({'ResultCode': 1, 'ResultDesc': 'Invalid JSON'})
    
    return JsonResponse({'ResultCode': 1, 'ResultDesc': 'Invalid method'})
