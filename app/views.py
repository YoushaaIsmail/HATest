from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Reply


def show(request):

    return render(request, 'test.html')



@require_POST
def submit_reply(request):
    """Receive the RSVP form and save a new Reply."""
    name = request.POST.get('name', '').strip()
    des = request.POST.get('des', '').strip()
    state_raw = request.POST.get('state', 'false').strip().lower()

    if not name or not des:
        return JsonResponse(
            {'success': False, 'error': 'الاسم والرسالة مطلوبان'},
            status=400
        )

    state = state_raw == 'true'

    reply = Reply.objects.create(name=name, Des=des, state=state)

    return JsonResponse({
        'success': True,
        'reply': {
            'id': reply.id,
            'name': reply.name,
            'des': reply.Des,
            'state': reply.state,
        }
    })