from django.contrib.auth import get_user_model, models as auth_models
from rest_framework.viewsets import ModelViewSet
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.exceptions import MethodNotAllowed

UserModel = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserModel
        fields = [
            'id','username', 'email', 
            'is_active', 'is_staff', 'date_joined', 
            'last_login', 'first_name', 'last_name',
        ]

class User(ModelViewSet):
    queryset = UserModel.objects.all().order_by('id')
    serializer_class = UserSerializer
    filterset_fields = {
        'id': ['exact'],
        'username': ['icontains'],
        'email': ['icontains'],
        'is_active': ['exact'],
        'is_staff': ['exact'],
        'first_name': ['icontains'],
        'last_name': ['icontains'],
    }

    def perform_create(self, serializer):
        raise MethodNotAllowed('POST', detail='Creating users is not allowed.')

    def perform_update(self, serializer):
        raise MethodNotAllowed('PUT', detail='Updating users is not allowed.')

    def perform_partial_update(self, serializer):
        raise MethodNotAllowed('PATCH', detail='Partial updating users is not allowed.')
    
    def perform_destroy(self, instance):
        raise MethodNotAllowed('DELETE', detail='Deleting users is not allowed.')

    
    
    @action(detail=True, methods=['post'])
    def assignGroup(self, request, pk=None):
        user = self.get_object()
        group_id = request.data.get('group_id')
        if group_id:
            try:
                group = auth_models.Group.objects.get(id=group_id)
                user.groups.add(group)
                return Response({'status': 'group added'})
            except auth_models.Group.DoesNotExist:
                return Response({'status': 'group not found'}, status=404)
        return Response({'status': 'no group specified'}, status=400)
    
    @action(detail=True, methods=['delete'])
    def removeGroup(self, request, pk=None):
        user = self.get_object()
        group_id = request.data.get('group_id')
        if group_id:
            try:
                group = auth_models.Group.objects.get(id=group_id)
                user.groups.remove(group)
                return Response({'status': 'group removed'})
            except auth_models.Group.DoesNotExist:
                return Response({'status': 'group not found'}, status=404)
        return Response({'status': 'no group specified'}, status=400)

    @action(detail=True, methods=['get'])
    def listGroups(self, request, pk=None):
        user = self.get_object()
        groups = user.groups.all()
        group_data = [{'id': group.id, 'name': group.name} for group in groups]
        return Response({'groups': group_data})