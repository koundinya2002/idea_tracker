from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from .models import Action
from .serializers import ActionSerializer, ActionStatusSerializer
from ideas.models import Idea
from django.http import Http404


class TaskView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request, pk, id):
        actionable = get_object_or_404(Action, id=pk)
        idea = get_object_or_404(Idea, id=id)
        if (actionable.author or idea.owner) != request.user :
            return Response(
                {
                    "warning": "unauthorized"
                }, status=status.HTTP_403_FORBIDDEN
            )
        if actionable.project != idea:
            return Response(
                {
                    "error": "no project-task combination found."
                }, status=status.HTTP_400_BAD_REQUEST
            )
        actionable_serializer = ActionSerializer(actionable)
        return Response (
            {
                "task": actionable_serializer.data
            }, status=status.HTTP_200_OK
        )
    
    def patch(self, request, pk, id):
        try:
            actionable = get_object_or_404(Action, id=pk)
            idea = get_object_or_404(Idea, id=id)
            if (actionable.author or idea.owner) != request.user :
                return Response(
                    {
                        "warning": "unauthorized"
                    }, status=status.HTTP_403_FORBIDDEN
                )
            if actionable.project != idea:
                return Response(
                    {
                        "error": "no project-task combination found."
                    }, status=status.HTTP_400_BAD_REQUEST
                )
            data = [x for x in request.data.keys()]
            if (len(data) == 1)  and (data[0]) == 'status':
                print("using ActionStatusSerializer")
                action_serializer = ActionStatusSerializer(actionable, data=request.data)
            else:
                print("using ActionSerializer")
                action_serializer = ActionSerializer(actionable, data=request.data, partial=True)
            if action_serializer.is_valid():
                action_serializer.save()
                return Response(
                    {
                        "message": "task updated successfully"
                    }, status=status.HTTP_202_ACCEPTED
                )
            return Response(
                {
                    "error": f"errors"
                    # "error": f"{action_serializer.errors}"
                }, status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            return Response(
                {
                    "error": e
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    def delete(self, request, pk, id):
        try:
            actionable = get_object_or_404(Action, id=pk)
            idea = get_object_or_404(Idea, id=id)
            if (actionable.author or idea.owner) != request.user :
                return Response(
                    {
                        "warning": "unauthorized"
                    }, status=status.HTTP_403_FORBIDDEN
                )
            if actionable.project != idea:
                return Response(
                    {
                        "error": "no project-task combination found."
                    }, status=status.HTTP_400_BAD_REQUEST
                )
            if actionable.delete():
                return Response(
                    {
                        "message": "task deleted successfully"
                    }, status=status.HTTP_202_ACCEPTED
                )
            else:
                return Response(
                    {
                        "error": "failed to delete task"
                    }, status=status.HTTP_400_BAD_REQUEST
                )
        except Http404:
            return Response({"error":"idea not found"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response(
                {
                    "error": e
                }, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )