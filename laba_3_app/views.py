from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Card
import json


@require_http_methods(["GET"])
def card_list(request):
    cards = Card.objects.all()

    color = request.GET.get('color')
    value = request.GET.get('value')

    if color:
        cards = cards.filter(color=color)
    if value is not None:
        cards = cards.filter(value=value)

    cards_data = list(cards.values())
    return JsonResponse(cards_data, safe=False)

@require_http_methods(["GET"])
def get_card(request, pk):
    try:
        card = Card.objects.values().get(pk=pk)
        return JsonResponse(card)
    except Card.DoesNotExist:
        return JsonResponse({'error': 'card not found'}, status=404)


@csrf_exempt
@require_http_methods(["POST"])
def card_create(request):
    try:
        data = json.loads(request.body)
        card = Card.objects.create(
            color=data['color'],
            value=data['value'],
        )
        return JsonResponse({
            'id': card.id,
            'color': card.color,
            'value': card.value
        }, status=201)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)



@csrf_exempt
@require_http_methods(["PUT"])
def card_update(request, pk):
    try:
        card = Card.objects.get(pk=pk)
        data = json.loads(request.body)

        if 'color' in data:
            card.color = data['color']
        if 'value' in data:
            card.value = data['value']

        card.save()

        return JsonResponse({
            'id': card.id,
            'color': card.color,
            'value': card.value
        })

    except Card.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)

@csrf_exempt
@require_http_methods(["DELETE"])
def card_delete(request, pk):
    try:
        card = Card.objects.get(pk=pk)
        card.delete()
        return JsonResponse({'message': 'Product deleted successfully'}, status=204)
    except Card.DoesNotExist:
        return JsonResponse({'error': 'Product not found'}, status=404)