from django.contrib.auth.models import Group as GroupModel
from rest_framework.viewsets import ModelViewSet
from rest_framework import serializers
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import action

class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = GroupModel
        fields = ['name']

class Group(ModelViewSet):
    queryset = GroupModel.objects.all().order_by('id')
    filterset_fields = {
        'id': ['exact'],
        'name': ['icontains']
    }
    serializer_class = GroupSerializer

    @action(detail=True, methods=["get"])
    def listPermission(self, request, pk=None):
        group = self.get_object()
        permissions = group.permissions.all()
        permission_names = [{"codename": perm.codename, "name": perm.name} for perm in permissions]
        return Response(permission_names, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"])
    def addPermission(self, request, pk=None):
        group = self.get_object()
        permission_id = request.data.get("permission_id")
        if not permission_id:
            return Response({"error": "Permission ID is required."}, status=status.HTTP_400_BAD_REQUEST)    
        try:
            from django.contrib.auth.models import Permission
            permission = Permission.objects.get(id=permission_id)
            group.permissions.add(permission)
            return Response({"success": f"Permission '{permission_id}' added."}, status=status.HTTP_200_OK)
        except Permission.DoesNotExist:
            return Response({"error": "Permission not found."}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=["delete"])
    def removePermission(self, request, pk=None):
        group = self.get_object()
        permission_id = request.data.get("permission_id")
        if not permission_id:
            return Response({"error": "Permission ID is required."}, status=status.HTTP_400_BAD_REQUEST)
        try:
            from django.contrib.auth.models import Permission
            permission = Permission.objects.get(id=permission_id)
            group.permissions.remove(permission)
            return Response({"success": f"Permission '{permission_id}' removed."}, status=status.HTTP_200_OK)
        except Permission.DoesNotExist:
            return Response({"error": "Permission not found."}, status=status.HTTP_404_NOT_FOUND)

