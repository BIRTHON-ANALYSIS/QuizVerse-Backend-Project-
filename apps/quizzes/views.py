from django.shortcuts import render
from .models import Question,Quiz,QuizAttempt,QuizQuestion,UserAnswer
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import QuestionSerializer, QuizAttemptSerializer, QuizQuestion,QuestionDetailSerializer,ChoiceSerializer, QuizQuestionSerializer
from .quiz_services import QuizService


# Create your views here.
from rest_framework import generics

from .models import Category, Choice, Question, Quiz
from .serializers import (
    CategorySerializer,
    QuizSerializer,
)


class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class StartQuizView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, quiz_id):
        attempt = QuizService.start_quiz(
            request.user,
            quiz_id,
        )

        serializer = QuizAttemptSerializer(attempt)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )
class QuizListCreateView(generics.ListCreateAPIView):
    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer
    permission_classes = [IsAuthenticated]


    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class QuizDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer


class QuestionView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, attempt_id, order):

        question = QuizService.get_question(
            attempt_id,
            order,
        )

        serializer = QuestionDetailSerializer(question)

        return Response(serializer.data)

class QuestionListCreateView(generics.ListCreateAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [IsAuthenticated]





class ChoiceListCreateView(generics.ListCreateAPIView):
    queryset = Choice.objects.all()
    serializer_class = ChoiceSerializer
    permission_classes = [IsAuthenticated]


class ChoiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Choice.objects.all()
    serializer_class = ChoiceSerializer
    permission_classes = [IsAuthenticated]

class QuizQuestionListCreateView(generics.ListCreateAPIView):
    queryset = QuizQuestion.objects.all()
    serializer_class = QuizQuestionSerializer
    permission_classes = [IsAuthenticated]


class QuizQuestionDetailView(
    generics.RetrieveUpdateDestroyAPIView
):
    queryset = QuizQuestion.objects.all()
    serializer_class = QuizQuestionSerializer
    permission_classes = [IsAuthenticated]



class QuizQuestionListCreateView(generics.ListCreateAPIView):
    queryset = QuizQuestion.objects.all()
    serializer_class = QuizQuestionSerializer
    permission_classes = [IsAuthenticated]


class QuizQuestionDetailView(
    generics.RetrieveUpdateDestroyAPIView
):
    queryset = QuizQuestion.objects.all()
    serializer_class = QuizQuestionSerializer
    permission_classes = [IsAuthenticated]


class SaveAnswerView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, attempt_id):
        question_id = request.data.get("question")
        choice_id = request.data.get("selected_choice")

        if not question_id or not choice_id:
            return Response(
                {
                    "error": (
                        "question and selected_choice "
                        "are required."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            attempt = QuizAttempt.objects.get(
                id=attempt_id,
                user=request.user,
            )
        except QuizAttempt.DoesNotExist:
            return Response(
                {
                    "error": "Quiz attempt not found."
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        if attempt.status == QuizAttempt.Status.COMPLETED:
            return Response(
                {
                    "error": (
                        "This quiz has already been submitted."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            question = Question.objects.get(id=question_id)
            choice = Choice.objects.get(
                id=choice_id,
                question=question,
            )
        except (Question.DoesNotExist, Choice.DoesNotExist):
            return Response(
                {
                    "error": (
                        "Invalid question or choice."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        answer, created = UserAnswer.objects.update_or_create(
            attempt=attempt,
            question=question,
            defaults={
                "selected_choice": choice,
            },
        )

        return Response(
            {
                "message": (
                    "Answer saved."
                    if created
                    else "Answer updated."
                ),
                "answer_id": answer.id,
            },
            status=(
                status.HTTP_201_CREATED
                if created
                else status.HTTP_200_OK
            ),
        )
class SubmitQuizView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, attempt_id):
        try:
            attempt = QuizAttempt.objects.get(
                id=attempt_id,
                user=request.user,
            )

        except QuizAttempt.DoesNotExist:
            return Response(
                {
                    "error": "Quiz attempt not found."
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        try:
            result = QuizService.submit_quiz(
                attempt=attempt,
                user=request.user,
            )

        except PermissionError as error:
            return Response(
                {
                    "error": str(error)
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        except ValueError as error:
            return Response(
                {
                    "error": str(error)
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            result,
            status=status.HTTP_200_OK,
        )


class SubmitQuizView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, attempt_id):
        try:
            attempt = QuizAttempt.objects.get(
                id=attempt_id,
                user=request.user,
            )

        except QuizAttempt.DoesNotExist:
            return Response(
                {
                    "error": "Quiz attempt not found."
                },
                status=status.HTTP_404_NOT_FOUND,
            )

        try:
            result = QuizService.submit_quiz(
                attempt=attempt,
                user=request.user,
            )

        except PermissionError as error:
            return Response(
                {
                    "error": str(error)
                },
                status=status.HTTP_403_FORBIDDEN,
            )

        except ValueError as error:
            return Response(
                {
                    "error": str(error)
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            result,
            status=status.HTTP_200_OK,
        )
