from django.contrib.auth import authenticate
from django.shortcuts import render
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework import status
from rest_framework.authtoken.models import Token
from .serializers import RegisterSerializer

@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):

    ser_res = RegisterSerializer(data=request.data)

    if ser_res.is_valid():
        user = ser_res.save()
        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            'status': True,
            'message': 'User registered successfully',
            'token': token.key,
            'username': user.username,
        }, status=status.HTTP_201_CREATED)

    return Response(
        {
            'status': False,
            'errors': ser_res.errors
        },
        status=status.HTTP_400_BAD_REQUEST
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    username= request.data.get("username")
    password = request.data.get("password")
    # print(username,password)

    if not username or not password:
        return Response({
                'status':False,
                'message':'please provide both username and password'
            })
    user = authenticate(username=username, password=password)
   

    if user is  None:
        return Response({
            'status': False,
            'message': 'invalid username or password'
        })
    token, _ = Token.objects.get_or_create(user=user)
    return Response({
        'status': True,
            'message': 'Login successful',
            'token': token.key,
            'username': user.username
        
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def profile(request):

    return Response({
        'status': True,
        'message': 'Profile get successfully',
        'username': request.user.username,
        'email': request.user.email
    })

# logout

 
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):

    request.user.auth_token.delete()

    return Response({
        'status': True,
        'message': 'Logout successfully'
    })

    # return Response("Lets login...")