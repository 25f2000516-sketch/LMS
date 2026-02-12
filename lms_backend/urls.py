from django.http import HttpResponse

def home(request):
    return HttpResponse("LMS Backend Running Successfully ✅")

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),
    path('api/', include('library.urls')),
]
