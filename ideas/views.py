from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .serializers import IdeaSerializer
from .models import Idea
from django.shortcuts import get_object_or_404
from django.http import Http404
from actionables.models import Action
from actionables.serializers import ActionSerializer


class HomeView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        try:
            records = IdeaSerializer(Idea.objects.filter(owner_id=request.user.id), many=True)
            return Response(
            {
                "message": "successfully fetched",
                "ideas": records.data
            }, status = status.HTTP_200_OK
        )
        except Exception as e:
            print(f"unable to fetch ideas owing to: {e}")
            return Response(
                {
                    "error": "unable to fetch records at this point in time, try again later."
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    def post(self, request):
        try:
            record = IdeaSerializer(data=request.data)
            if record.is_valid():
                isinstance = record.save(owner=request.user)
                return Response(
                    {
                        "message": f"{isinstance.title} created successfully."
                    }, status=status.HTTP_201_CREATED
                )
            return Response(
                {
                    "error": record.errors
                }, status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {
                    "error": "failed to create project, try again later."
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class IdeaView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, id):
        try:
            record = get_object_or_404(Idea, id=id)
            if record.owner != request.user:
                return Response(
                    {
                        "warning": "unauthorized",
                    }, status=status.HTTP_403_FORBIDDEN
                )
            record_serializer = IdeaSerializer(record)
            actionables = Action.objects.filter(project_id=record.id)
            action_serializer = ActionSerializer(actionables, many=True)
            data = record_serializer.data
            data['actionables'] = action_serializer.data
            return Response (
                {
                    "message": f"{record.title} fetched successful",
                    "idea": data
                }, status=status.HTTP_200_OK
            )
        except Http404:
            return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response(
                {
                    "error": f"failed to retrive project owing to: {e}"
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request, id):
        try:
            idea = get_object_or_404(Idea, id=id)
            print(idea.title)
            if idea.owner != request.user:
                return Response(
                    {
                        "warning": "unauthorized"
                    }, status=status.HTTP_403_FORBIDDEN
                )
            actionable_serializer = ActionSerializer(data=request.data)
            print(actionable_serializer)
            if actionable_serializer.is_valid():
                print("actionable is valid")
                print(idea.id)
                actionable_serializer.save(author=request.user, project=idea)
                return Response(
                    {
                        "message": "task created successfully"
                    }, status=status.HTTP_201_CREATED
                )
            print("actionable is not valid")
            return Response(
                {
                    "error": actionable_serializer.errors
                }, status=status.HTTP_400_BAD_REQUEST
            )

        except Http404:
            return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response(
                {
                    "error": f"failed to retrive project owing to: {e}"
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def patch(self, request, id):
        try:
            record = get_object_or_404(Idea, id=id)
            if record.owner != request.user:
                return Response(
                    {
                        "warning": "unauthorized",
                    }, status=status.HTTP_403_FORBIDDEN
                )
            record_serializer = IdeaSerializer(record, data=request.data, partial=True)
            if record_serializer.is_valid():
                record_serializer.save()
                return Response(
                    {
                        "message": f"{record.title} updated successfully",
                        "idea": record_serializer.data
                    }, status=status.HTTP_202_ACCEPTED
                )
            return Response(
                {
                    "error": record.errors
                }, status=status.HTTP_400_BAD_REQUEST
            )
        except Http404:
            return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response(
                {
                    "error": f"failed to update project details"
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
    def delete(self, request, id):
        try:
            record = get_object_or_404(Idea, id=id)
            if record.owner != request.user:
                return Response(
                    {
                        "warning": "unauthorized",
                    }, status=status.HTTP_403_FORBIDDEN
                )
            record.delete()
            return Response(
                {
                    'message': "deleted successfully"
                }
            )
        except Http404:
            return Response({"error": "Idea not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response(
                {
                    "error": f"failed to delete project owing to: {e}"
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

