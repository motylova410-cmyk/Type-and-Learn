from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .excerpts import select_excerpts


def input_view(request):
    return render(request, "typeandlearn_app/input.html")


def start_view(request):
    if request.method != "POST":
        return redirect("input")

    text = request.POST.get("text", "")
    try:
        sentences = select_excerpts(text)
    except ValueError as error:
        return render(request, "typeandlearn_app/input.html", {"error": str(error), "text": text})

    request.session["sentences"] = sentences
    request.session["current_index"] = 0
    return redirect("practice")


def practice_view(request):
    sentences = request.session.get("sentences")
    current_index = request.session.get("current_index")
    if (
        not isinstance(sentences, list)
        or not isinstance(current_index, int)
        or not 0 <= current_index < len(sentences)
    ):
        return redirect("input")

    return render(
        request,
        "typeandlearn_app/practice.html",
        {
            "sentence": sentences[current_index],
            "round_number": current_index + 1,
            "total_rounds": len(sentences),
        },
    )


@require_POST
def complete_view(request):
    sentences = request.session.get("sentences")
    current_index = request.session.get("current_index")
    if (
        not isinstance(sentences, list)
        or not isinstance(current_index, int)
        or not 0 <= current_index < len(sentences)
    ):
        return redirect("input")

    if request.POST.get("typed_text", "") != sentences[current_index]:
        return render(
            request,
            "typeandlearn_app/practice.html",
            {
                "sentence": sentences[current_index],
                "round_number": current_index + 1,
                "total_rounds": len(sentences),
                "error": "Úryvek ještě není správně opsaný.",
                "typed_text": request.POST.get("typed_text", ""),
            },
        )

    next_index = current_index + 1
    if next_index == len(sentences):
        request.session.pop("sentences", None)
        request.session.pop("current_index", None)
        return redirect("done")

    request.session["current_index"] = next_index
    return redirect("practice")


def done_view(request):
    return render(request, "typeandlearn_app/done.html")


@require_POST
def reset_view(request):
    request.session.pop("sentences", None)
    request.session.pop("current_index", None)
    return redirect("input")
