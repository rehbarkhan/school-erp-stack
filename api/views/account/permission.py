from django.contrib.auth.models import Permission as PermissionModel
from rest_framework.viewsets import ModelViewSet
from rest_framework import serializers
from rest_framework.response import Response

class PermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = PermissionModel
        fields = ['id', 'codename', 'name']

class Permission(ModelViewSet):
    queryset = PermissionModel.objects.all().order_by('id')
    serializer_class = PermissionSerializer
    filterset_fields = {
        'id': ['exact'],
        'codename': ['icontains'],
        'name': ['icontains']
    }
    http_method_names = ['get']