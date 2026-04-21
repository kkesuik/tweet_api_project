from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import permissions, status
from . import serializers
from django.contrib.auth import login,logout
from tweet_api_project.models import Tweet
from .permissions import TweetUpdateDeletePermission

class TweetListView(APIView):
    
    serializer_class = serializers.TweetSerializer
    
    def get(self, request):
        tweets = Tweet.objects.all().order_by('-created_at')
        serializer = self.serializer_class(tweets,many= True)
        
        return Response(serializer.data)
    
    def post(self,request):
        serializer = self.serializer_class(data = request.data, context = {
            'user':request.user,
        })
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        return Response('リクエストの内容が間違っています',status = status.HTTP_400_BAD_REQUEST)
    
class TweetUpdateDeleteView(APIView):
    
    serializer_class = serializers.TweetSerializer
    permission_classes = (TweetUpdateDeletePermission,)
    
    def get_object(self, request, pk):
     obj = Tweet.objects.get(pk=pk)
     self.check_object_permissions(request, obj)
     return obj


    def put(self, request, pk):
     tweet = self.get_object(request,pk)
     serializer = self.serializer_class(tweet, data = request.data)
     if serializer.is_valid(raise_exception =True):
        serializer.save()
     return Response(serializer.data)

    def delete(self,request,pk):
     tweet = self.get_object(request,pk)
     tweet.delete()
     return Response(status = status.HTTP_204_NO_CONTENT)



class UserRegistView(APIView):
    
    serializer_class = serializers.UserRegistSerializer
    permission_classes = [permissions.AllowAny,]
    
    def post(self,request):
        serializer = self.serializer_class(data = request.data)
        if serializer.is_valid(raise_exception = True):
            serializer.save()
            return Response(serializer.data, status = status.HTTP_201_CREATED)
        return Response(serializer.data)

class UserLoginView(APIView):
    serializer_class = serializers.UserLoginSerializer
    permission_classes = [permissions.AllowAny,]
    
    def post(self,request):
        serializer = self.serializer_class(
            data = request.data, context = {'request':request}
        )
        if serializer.is_valid(raise_exception = True):
            user = serializer.validated_data['user']
            login(request,user)    
            return Response('ログインしました',status = status.HTTP_202_ACCEPTED)
        return Response('リクエストが誤っています', status = status.HTTP_400_BADREQUEST )
    

 