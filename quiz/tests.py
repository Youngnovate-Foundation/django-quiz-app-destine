from django.test import TestCase
from django.urls import reverse
from .models import Quiz, Question, Answer

# Create your tests here.
class QuizModelTests(TestCase):
    def setUp(self):
        self.quiz = Quiz.objects.create(title="Sample", description="desc")
        q1 = Question.objects.create(quiz=self.quiz, question_text="What?")
        Answer.objects.create(question=q1, answer_text="A", is_correct=True)
        Answer.objects.create(question=q1, answer_text="B", is_correct=False)

    def test_quiz_has_question(self):
        self.assertEqual(self.quiz.questions.count(), 1)
        q = self.quiz.questions.first()
        self.assertEqual(q.answer_set.count(), 2)


class QuizFlowTests(TestCase):
    def setUp(self):
        self.quiz = Quiz.objects.create(title="Flow", description="desc")
        q1 = Question.objects.create(quiz=self.quiz, question_text="Q1")
        a1 = Answer.objects.create(question=q1, answer_text="Correct", is_correct=True)
        Answer.objects.create(question=q1, answer_text="Wrong", is_correct=False)

    def test_take_quiz(self):
        client = self.client
        start = client.get(reverse("quiz:start_quiz", args=[self.quiz.id]))
        # should redirect to first question
        resp = client.get(reverse("quiz:quiz_question", args=[self.quiz.id, 0]))
        self.assertEqual(resp.status_code, 200)
        # post answer (pick the correct one)
        q = self.quiz.questions.first()
        correct = q.answer_set.filter(is_correct=True).first()
        resp2 = client.post(
            reverse("quiz:quiz_question", args=[self.quiz.id, 0]),
            {"answer": correct.id},
        )
        # after posting should redirect to result (only one question)
        self.assertEqual(resp2.status_code, 302)
        # result page
        res = client.get(reverse("quiz:quiz_result", args=[self.quiz.id]))
        self.assertContains(res, "Score")
