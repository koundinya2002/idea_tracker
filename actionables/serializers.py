from rest_framework import serializers
from .models import Action

class ActionSerializer(serializers.ModelSerializer):
    created_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', read_only=True)
    expected_due = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S')
    updated_at = serializers.DateTimeField(format='%Y-%m-%d %H:%M:%S', read_only=True)
    class Meta:
        model = Action
        fields = ['id', 'title', 'description', 'status', 'created_at', 'expected_due', 'updated_at']
        extra_kwargs = {
            'id': {'read_only': True}
        }

class ActionStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Action
        fields = ['status']
        