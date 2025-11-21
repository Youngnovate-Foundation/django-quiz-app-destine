from django.shortcuts import render, get_object_or_404, redirect
from .models import Quiz, Question, Answer
from django.urls import reverse

# Create your views here.
def quiz_list(request):
    quizzes = Quiz.objects.all()
    return render(request, "quiz/quiz_list.html", {"quizzes": quizzes})


def start_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    # initialize session data for this quiz
    session_key = f"quiz_{quiz_id}_state"
    request.session[session_key] = {
        "current_index": 0,
        "score": 0,
        "answers": [],  # store (question_id, chosen_answer_id)
    }
    request.session.modified = True
    return redirect("quiz:quiz_question", quiz_id=quiz_id, question_index=0)


def quiz_question(request, quiz_id, question_index):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    questions = list(quiz.questions.all())
    if question_index < 0 or question_index >= len(questions):
        return redirect("quiz:quiz_result", quiz_id=quiz_id)

    question = questions[question_index]
    session_key = f"quiz_{quiz_id}_state"
    state = request.session.get(session_key)

    if request.method == "POST":
        chosen_answer_id = int(request.POST.get("answer", 0))
        # find chosen answer and update score if correct
        try:
            chosen = Answer.objects.get(pk=chosen_answer_id, question=question)
        except Answer.DoesNotExist:
            chosen = None

        if state is None:
            # If session expired or missing, re-init
            state = {"current_index": 0, "score": 0, "answers": []}

        # record answer
        state["answers"].append(
            {
                "question_id": question.id,
                "chosen_answer_id": chosen_answer_id,
                "was_correct": chosen.is_correct if chosen else False,
            }
        )
        if chosen and chosen.is_correct:
            state["score"] += 1

        state["current_index"] = question_index + 1
        request.session[session_key] = state
        request.session.modified = True

        # go to next question or result
        if state["current_index"] >= len(questions):
            return redirect("quiz:quiz_result", quiz_id=quiz_id)
        else:
            return redirect(
                "quiz:quiz_question",
                quiz_id=quiz_id,
                question_index=state["current_index"],
            )

    total = len(questions)
    progress = question_index + 1
    answers = question.answer_set.all()
    # calculate percent progress for the progress bar
    percent_progress = int((progress / total) * 100) if total > 0 else 0
    percent_progress_css = f"{percent_progress}%"
    return render(
        request,
        "quiz/quiz_question.html",
        {
            "quiz": quiz,
            "question": question,
            "answers": answers,
            "progress": progress,
            "total": total,
            "percent_progress": percent_progress,
            "percent_progress_css": percent_progress_css,
            "question_index": question_index,
        },
    )


def quiz_result(request, quiz_id):
    quiz = get_object_or_404(Quiz, pk=quiz_id)
    session_key = f"quiz_{quiz_id}_state"
    state = request.session.get(session_key, None)
    total_questions = quiz.questions.count()
    score = state["score"] if state else 0
    percentage = int((score / total_questions) * 100) if total_questions > 0 else 0

    # short message
    if percentage >= 80:
        message = "Excellent"
    elif percentage >= 50:
        message = "Good"
    else:
        message = "Needs improvement"

    return render(
        request,
        "quiz/quiz_result.html",
        {
            "quiz": quiz,
            "score": score,
            "total": total_questions,
            "percentage": percentage,
            "message": message,
        },
    )


def retry_quiz(request, quiz_id):
    session_key = f"quiz_{quiz_id}_state"
    if session_key in request.session:
        del request.session[session_key]
    return redirect("quiz:start_quiz", quiz_id=quiz_id)
