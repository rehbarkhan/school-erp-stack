from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.shortcuts import redirect , render
from django.contrib.auth.decorators import login_required

def vue_render(request):
    if settings.DEBUG:
        return render(request, 'vue_render.html')
    else:
        return render(request, 'dist/index.html')

def index(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return vue_render(request)

@login_required(login_url='/')
def app(request):
    return vue_render(request)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    re_path(r'app/', app, name='dashboard'),
    path('', index, name='index'),
    
]
