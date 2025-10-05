import json

from django.contrib.auth.models import User
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Hat


#Response Messages
BAD_HAT_FIELDS_MSG = '''Creating a new Hat requires fields 'fullSize', 'fractionSize', 'material', and 'purpose'.'''



def index(request):
    return HttpResponse('Here I am. Rock you like a hurricane!')


@csrf_exempt
def handle_hat(request, hat_id=None):
    meth = request.method

    if meth == 'GET':
        return get_hat(request, hat_id)
    elif meth == 'POST':
        return create_hat(request)
    elif meth == 'PUT':
        return update_hat(request, hat_id)
    elif meth == 'DELETE':
        return delete_hat(request, hat_id)
    else:
        return HttpResponseBadRequest('Invalid HTTP Method')


def get_hat(request, hat_id=None):
    if hat_id is None:
        hats = Hat.objects.all()
        return HttpResponse(json.dumps([ hat.to_dict() for hat in hats ]))

    hat_qs = Hat.objects.filter(pk=hat_id)

    if len(hat_qs) > 0:
        return HttpResponse(json.dumps(hat_qs[0].to_dict()))

    return json.dumps([])


def create_hat(request):
    if 'application/json' not in request.content_type:
        return HttpResponseBadRequest('Content Type must be "application/json"')

    #Placeholder user for now
    u = User.objects.get(pk=1)

    print(f'Request fields {dir(request)}')
    print(f'Request body: {request.body}')
    print(f'Request POST dict: {request.POST}')

    try:
        hat_fields = json.loads(request.body)
    except Exception as e:
        return HttpResponseBadRequest(f'Could not read request body: {e}')

    try:
        new_hat = Hat.objects.create(
            full_size=hat_fields['fullSize'],
            fraction_size=hat_fields['fractionSize'],
            material=hat_fields['material'],
            purpose=hat_fields['purpose'],
            create_user=u
        )
    except KeyError as ke:
        print(f'Key error: {ke}')
        return HttpResponseBadRequest(BAD_HAT_FIELDS_MSG)

    return HttpResponse(
        json.dumps(new_hat.to_dict()),
        content_type='application/json',
        status=201
    )


def update_hat(request, hat_id=None):
    #Require JSON content type
    return HttpResponse('Update hat')


def delete_hat(request, hat_id=None):
    return HttpResponse('Delete Hat')
