from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegistrationSerializer, ProfileSerializer
from rest_framework.permissions import IsAuthenticated
from django.http import Http404


class RegistrationView(APIView):
    authentication_classes = [] 
    permission_classes = []
    def post(self, request):
        try:
            user = RegistrationSerializer(data=request.data)
            if user.is_valid():
                user.save()
                return Response(
                    {
                        "message": f"memeber {request.data['username']} has successfully registrated."
                    }, status=status.HTTP_201_CREATED
                )
            return Response(
                {
                    "error": user.errors
                }, status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {
                    "error": "memeber registration failed"
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        try:
            user_serializer = ProfileSerializer(request.user)
            return Response(
                {
                    "user": user_serializer.data
                }, status=status.HTTP_200_OK
            )
        except Http404:
            return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response(
                {
                    "error": "failed to fetch memeber"
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    def patch(self, request):
        try:
            serializer = ProfileSerializer(request.user, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(
                    {
                        "operator": serializer.data
                    }, status=status.HTTP_202_ACCEPTED
                )
            return Response(
                {
                    'error': serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST
            )
        except Http404:
            return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response(
                {
                    "error": "failed to fetch memeber"
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
