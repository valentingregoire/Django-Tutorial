from typing import final, override

from django.http import HttpRequest, HttpResponse
from django.utils import timezone
from django.views import generic

from .models import Question


@final
class IndexView(generic.ListView):
    model = Question
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    @override
    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.filter(pub_date__lte=timezone.now()).order_by(
            "-pub_date"
        )[:5]


@final
class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"


@final
class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"


# def index(request: HttpRequest) -> HttpResponse:
#     latest_question_list = Question.objects.order_by("-pub_date")[:5]
#     context = {"latest_question_list": latest_question_list}
#     return render(request, "polls/index.html", context)
#
#
# def detail(request: HttpRequest, question_id: int) -> HttpResponse:
#     question = get_object_or_404(Question, pk=question_id)
#     return render(request, "polls/detail.html", {"question": question})
#
#
# def results(_: HttpRequest, question_id: int) -> HttpResponse:
#     return HttpResponse(f"Result of {question_id}")


def vote(_: HttpRequest, question_id: int) -> HttpResponse:
    return HttpResponse(f"Vote on question {question_id}.")
