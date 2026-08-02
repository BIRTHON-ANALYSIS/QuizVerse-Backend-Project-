from django.urls import path

from .views import(
    CategoryDetailView,
    CategoryListCreateView,
    ChoiceDetailView,
    ChoiceListCreateView,
    QuizDetailView,
    QuizListCreateView,
    QuizQuestionDetailView,
    QuizQuestionListCreateView,StartQuizView,QuestionView,QuestionListCreateView,SaveAnswerView,SubmitQuizView)

urlpatterns = [ 
    path(       "categories/",        CategoryListCreateView.as_view(),        name="category-list",
),
    path(
        "categories/<int:pk>/",
        CategoryDetailView.as_view(),
        name="category-detail",
    ),

    path(
        "quizzes/",
        QuizListCreateView.as_view(),
        name="quiz-list",
    ),
    path(
        "quizzes/<int:pk>/",
        QuizDetailView.as_view(),
        name="quiz-detail",
    ),
    path(
        "quizzes/<int:quiz_id>/start/",
        StartQuizView.as_view(),
        name="start-quiz",
    ),
    path(
    "attempts/<int:attempt_id>/questions/<int:order>/",
    QuestionView.as_view(),
    name="question-detail",
),
    path(
        "attempts/<int:attempt_id>/questions/",
        QuestionListCreateView.as_view(),
        name="question-list",
        
    ),
    path(
        "choices/",
        ChoiceListCreateView.as_view(),
        name="choice-list",
    ),
    path(
        "choices/<int:pk>/",
        ChoiceDetailView.as_view(),
        name="choice-detail",
    ),
    path(
        "quiz-questions/",
        QuizQuestionListCreateView.as_view(),
        name="quiz-question-list",
    ),
    path(
        "quiz-questions/<int:pk>/",
        QuizQuestionDetailView.as_view(),
        name="quiz-question-detail",
    ),
    path(
    "attempts/<int:attempt_id>/answers/",
    SaveAnswerView.as_view(),
    name="save-answer",
),     

    path(
        "attempts/<int:attempt_id>/submit/",
        SubmitQuizView.as_view(),
        name="submit-quiz",
    ),
]