from django.shortcuts import get_object_or_404

from apps.quizzes.models import Quiz, QuizAttempt, QuizQuestion
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from rest_framework.permissions import IsAuthenticated

class QuizService:

    @staticmethod
    def start_quiz(user, quiz_id):
        quiz = get_object_or_404(Quiz, id=quiz_id)

        attempt = QuizAttempt.objects.create(
            user=user,
            quiz=quiz,
        )

        return attempt


    def get_question(attempt_id, order):
        attempt = get_object_or_404(
            QuizAttempt,
            id=attempt_id,
        )

        quiz_question = get_object_or_404(
            QuizQuestion,
            quiz=attempt.quiz,
            order=order,
        )

        return quiz_question.question


from django.utils import timezone

from apps.quizzes.models import QuizAttempt


class QuizService:

    # Keep your existing methods above

    @staticmethod
    def submit_quiz(attempt, user):
        if attempt.user != user:
            raise PermissionError(
                "You are not allowed to submit this attempt."
            )

        if attempt.status == QuizAttempt.Status.COMPLETED:
            raise ValueError(
                "This quiz has already been submitted."
            )

        quiz_questions = attempt.quiz.quiz_questions.select_related(
            "question"
        )

        total_questions = quiz_questions.count()

        correct_answers = 0

        results = []

        for quiz_question in quiz_questions:
            question = quiz_question.question

            try:
                user_answer = attempt.answers.get(
                    question=question
                )
                selected_choice = user_answer.selected_choice

            except attempt.answers.model.DoesNotExist:
                selected_choice = None

            correct_choice = question.choices.filter(
                is_correct=True
            ).first()

            is_correct = (
                selected_choice is not None
                and selected_choice == correct_choice
            )

            if is_correct:
                correct_answers += 1

            results.append(
                {
                    "question_id": question.id,
                    "question": question.text,
                    "selected_choice": (
                        selected_choice.text
                        if selected_choice
                        else None
                    ),
                    "correct_choice": (
                        correct_choice.text
                        if correct_choice
                        else None
                    ),
                    "is_correct": is_correct,
                    "explanation": question.explanation,
                }
            )

        percentage = (
            correct_answers / total_questions * 100
            if total_questions > 0
            else 0
        )

        attempt.score = correct_answers
        attempt.percentage = percentage
        attempt.status = QuizAttempt.Status.COMPLETED
        attempt.submitted_at = timezone.now()

        attempt.save()

        passed = percentage >= attempt.quiz.passing_score

        return {
            "attempt_id": attempt.id,
            "score": correct_answers,
            "total_questions": total_questions,
            "percentage": round(percentage, 2),
            "passed": passed,
            "results": results,
        }


class QuizResultView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, attempt_id):
        try:
            attempt = QuizAttempt.objects.select_related(
                "quiz"
            ).get(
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

        if attempt.status != QuizAttempt.Status.COMPLETED:
            return Response(
                {
                    "error": "This quiz has not been submitted yet."
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        quiz_questions = (
            attempt.quiz.quiz_questions
            .select_related("question")
            .prefetch_related("question__choices")
        )

        results = []

        for quiz_question in quiz_questions:
            question = quiz_question.question

            user_answer = attempt.answers.filter(
                question=question
            ).select_related(
                "selected_choice"
            ).first()

            selected_choice = (
                user_answer.selected_choice
                if user_answer
                else None
            )

            correct_choice = question.choices.filter(
                is_correct=True
            ).first()

            results.append(
                {
                    "question_id": question.id,
                    "question": question.text,
                    "selected_answer": (
                        selected_choice.text
                        if selected_choice
                        else None
                    ),
                    "correct_answer": (
                        correct_choice.text
                        if correct_choice
                        else None
                    ),
                    "is_correct": (
                        selected_choice == correct_choice
                        if selected_choice
                        else False
                    ),
                    "explanation": question.explanation,
                }
            )

        passed = (
            attempt.percentage
            >= attempt.quiz.passing_score
        )

        return Response(
            {
                "attempt_id": attempt.id,
                "quiz": attempt.quiz.title,
                "score": attempt.score,
                "total_questions": quiz_questions.count(),
                "percentage": attempt.percentage,
                "passing_score": (
                    attempt.quiz.passing_score
                ),
                "passed": passed,
                "submitted_at": attempt.submitted_at,
                "results": results,
            },
            status=status.HTTP_200_OK,
        )

