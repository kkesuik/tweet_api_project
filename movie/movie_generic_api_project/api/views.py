from django.shortcuts import render
from .models import Movie,Role, Staff
from .serializers import Movieserializer, RoleDetailserializer, StaffDetailserializer, UserRegistserializer, UserLoginserializer
from rest_framework import generics, permissions, status
from django.contrib.auth import login
from rest_framework.response import Response

class MovieListCreate(generics.ListCreateAPIView):
    serializer_class = Movieserializer
    
    def get_queryset(self):
        return Movie.objects.filter(is_accepted = True)
    
class MovieRetrieve(generics.RetrieveAPIView):
    queryset= Movie.objects.all()
    serializer_class = Movieserializer
    
class RoleRetrieve(generics.RetrieveAPIView):
    queryset= Role.objects.all()
    serializer_class = RoleDetailserializer
    
class StaffRetrieve(generics.RetrieveAPIView):
    queryset= Staff.objects.all()
    serializer_class = StaffDetailserializer
    
class RegistUser(generics.CreateAPIView):
    serializer_class = UserRegistserializer
    permission_classes = [permissions.AllowAny]
    
class LoginUser(generics.GenericAPIView):
    serializer_class = UserLoginserializer
    permissions_classes = [permissions.AllowAny]
                           
    def post(self,request):
        serializer = self.get_serializer(data=request.data, context = {
            'request': request,
        })
        if serializer.is_valid(raise_exception= True):
           user = serializer.validated_data['user']
           login(request,user) 
           return Response('ログインしました',status = status.HTTP_202_ACCEPTED)
        return Response('リクエストに誤りがあります',status = status.HTTP_400_BAD_REQUEST)