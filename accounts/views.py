from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse('Welcome to my Bank!')

def login(request):
    return HttpResponse('Please Login!')