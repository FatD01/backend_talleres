from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import TipoTaller, Taller
from .serializers import TipoTallerSerializer, TallerSerializer, TallerDetailSerializer

class TipoTallerViewSet(viewsets.ModelViewSet):
    queryset = TipoTaller.objects.all()
    serializer_class = TipoTallerSerializer
    
    @action(detail=True, methods=['get'])
    def talleres(self, request, pk=None):
        tipo_taller = self.get_object()
        talleres = tipo_taller.talleres.all()
        serializer = TallerSerializer(talleres, many=True)
        return Response(serializer.data)

class TallerViewSet(viewsets.ModelViewSet):
    queryset = Taller.objects.select_related('tipo_taller').all()
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return TallerDetailSerializer
        return TallerSerializer
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)
