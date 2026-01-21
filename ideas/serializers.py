from rest_framework import serializers
from .models import Idea

class IdeaSerializer(serializers.ModelSerializer):
    updated_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M:%S", read_only=True)
    class Meta:
        model = Idea
        fields = ['id', 'title', 'documentation', 'updated_at']
        extra_kwargs = {
            'id': {'read_only': True}
        }
    