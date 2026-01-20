from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import RegistrationSerializer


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
                    "error": f"memeber registration failed"
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
