from django.shortcuts import render
from django.http import Http404

# Create your views here.
def site(request):
    if request.method == 'GET':
        return render(
            request=request,
            template_name='index.html'
        )
    return Http404("Invalid Request")