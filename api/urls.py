from django.urls import path, include
from django.apps import apps
from rest_framework.routers import DefaultRouter
from api import views

routers = DefaultRouter()
EXCLUDE_MODELVIEWS = []
for model in apps.get_app_config('api').get_models():
    model_name = model._meta.object_name
    if model_name not in EXCLUDE_MODELVIEWS:
        routers.register(
            r'{}'.format(model_name),
            getattr(views, model_name),
            basename=model_name
        )

CUSTOM_MODEL_VIEWSETS=['User','Group', 'Permission']

for view_name in CUSTOM_MODEL_VIEWSETS:
    routers.register(
        r'{}'.format(view_name),
        getattr(views, view_name),
        basename=view_name
    )

ROUTE_VIEWS = []

CUSTOM_VIEWS = ['Login']

for view_name in CUSTOM_VIEWS:
    ROUTE_VIEWS.append(
        path('{}'.format(view_name), getattr(views, view_name).as_view(), name=view_name)
    )

urlpatterns = [
    path('', include(routers.urls)),
    
] + ROUTE_VIEWS