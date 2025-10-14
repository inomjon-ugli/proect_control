from rest_framework import serializers

from accounts.models import User

from .models.project import Project


class ProjectSerializer(serializers.Serializer):
    
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=255)
    description = serializers.CharField()
    updated_at = serializers.DateTimeField(read_only=True)

    def create(self, validated_data):
        return Project.objects.create(**validated_data)
    
    def update(self,instance, validated_data):
        Project.objects.filter(id=instance.id).update(**validated_data)
        return instance

    def save(self, **kwargs):
        validated_data = {**self.validated_data, **kwargs}
        if self.instance:
            self.instance = self.update(self.instance, validated_data)
        else:
            self.instance = self.create(validated_data)
        return self.instance


class ProjectDetailSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField(max_length=255)
    description = serializers.CharField()
    updated_at = serializers.DateTimeField(read_only=True)
    owner = serializers.SerializerMethodField()
    members = serializers.SerializerMethodField()

    def get_members(self, obj):
        return [m.id for m in obj.members.all()]
    
    def get_owner(self, obj):
        if obj.owner:
            return {
                "id": obj.owner.id,
                "username": obj.owner.username,
                "email": obj.owner.email
            }
        return None