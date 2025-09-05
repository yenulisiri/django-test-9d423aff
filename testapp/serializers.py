from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input_1', 'input_2', 'operation', 'result', 'timestamp']
        read_only_fields = ['result', 'timestamp']