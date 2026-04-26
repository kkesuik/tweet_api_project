from rest_framework import serializers
from .models import Movie,Role,Staff
from django.contrib.auth.models import User
from django.contrib.auth import authenticate


class Staffserializer(serializers.ModelSerializer):
    
    class Meta:
        model = Staff
        fields = ['name', 'birthday']

class Roleserializer(serializers.ModelSerializer):
    staffs = Staffserializer(many= True, read_only= True)
    
    class Meta:
        model = Role
        fields = ['name', 'staffs']
        

class Movieserializer(serializers.ModelSerializer):
    roles = Roleserializer(many= True, read_only= True) #modelのnameとリンクしている必要あり
    
    class Meta:
        model = Movie
        fields = ['id' , 'name' , 'year' , 'content', 'roles']

class RoleDetailserializer(serializers.ModelSerializer):
    staffs = Staffserializer(many= True, read_only= True)
    movie = serializers.StringRelatedField()
    
    class Meta:
        model = Role
        fields = ['name', 'staffs', 'movie']
        
class StaffDetailserializer(serializers.ModelSerializer):
    roles = serializers.StringRelatedField(many= True)
    
    class Meta:
        model = Staff
        fields = ['name', 'birthday', 'roles']
        
class UserRegistserializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email' ,'password']
        extra_kwargs = {'password': {'write_only': True}}
        
    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        user.set_password(validated_data['password'])
        return user
    
class UserLoginserializer(serializers.Serializer):
    
    username = serializers.CharField(write_only = True)
    password = serializers.CharField(write_only = True, 
                                     style = {'input_type' : 'password'})
    
    def validate(self, data):
        username = data.get('username')
        password = data.get('password')
        
        if username and password : 
            user = authenticate(request = self.context.get('request'),
                                username = username, password = password)
            
            if not user:
                raise serializers.ValidationError('認証できません')
        else:
            raise serializers.ValidationError('ユーザー名とパスワードを入力してください')
        
        data['user'] = user
        return data