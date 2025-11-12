from django.shortcuts import render
from .models import Question, Choice
from django.shortcuts import get_object_or_404,redirect
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.views import generic
from django.utils import timezone
# Create your views here.
class IndexView(generic.ListView):
    template_name = "poll/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by("-publication_date")[:5]
    
    def get_queryset(self):
        """
        Return the last five published questions (not including those set to be
        published in the future).
        """
        return Question.objects.filter(publication_date__lte=timezone.now()).order_by("-publication_date")[
        :5
    ]
class DetailView(generic.DetailView):
    model = Question
    template_name = "poll/detail.html"
    
    def get_queryset(self):
        """
        Exclude any question that aren't published yet
        """
        return Question.objects.filter(publication_date__lte=timezone.now())
    
class ResultsView(generic.DetailView):
    model = Question
    template_name = "poll/results.html"
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form with an error message
        return render(request, "poll/detail.html", {
            "question": question,
            "error_message": "You did not select a choice.",
        })
    else:
        selected_choice.votes += 1  # increment correctly
        selected_choice.save()
        # Redirect to the results page for this question
        return HttpResponseRedirect(reverse("poll:results", args=(question.id,)))
