from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from uuid import uuid4

from .excerpts import select_excerpts


def lesson_id_for(request):
    lesson_id = request.session.get("lesson_id")
    if not lesson_id:
        lesson_id = uuid4().hex
        request.session["lesson_id"] = lesson_id
    return lesson_id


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
    request.session["lesson_id"] = uuid4().hex
    request.session.pop("elapsed_ms", None)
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
            "lesson_id": lesson_id_for(request),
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
                "lesson_id": lesson_id_for(request),
                "error": "Úryvek ještě není správně opsaný.",
                "typed_text": request.POST.get("typed_text", ""),
            },
        )

    next_index = current_index + 1
    if next_index == len(sentences):
        raw_elapsed = request.POST.get("elapsed_ms", "")
        try:
            elapsed_ms = int(raw_elapsed)
        except ValueError:
            elapsed_ms = -1
        if 0 <= elapsed_ms <= 86_400_000:
            request.session["elapsed_ms"] = elapsed_ms
        request.session.pop("sentences", None)
        request.session.pop("current_index", None)
        request.session.pop("lesson_id", None)
        return redirect("done")

    request.session["current_index"] = next_index
    return redirect("practice")


def done_view(request):
    sentences = request.session.get("sentences")
    current_index = request.session.get("current_index")
    if isinstance(sentences, list) and isinstance(current_index, int) and 0 <= current_index < len(sentences):
        return redirect("practice")

    elapsed_ms = request.session.get("elapsed_ms")
    elapsed_time = None
    if isinstance(elapsed_ms, int) and 0 <= elapsed_ms <= 86_400_000:
        minutes, seconds = divmod((elapsed_ms + 500) // 1000, 60)
        elapsed_time = f"{minutes}:{seconds:02d}"
    return render(request, "typeandlearn_app/done.html", {"elapsed_time": elapsed_time})


@require_POST
def reset_view(request):
    request.session.pop("sentences", None)
    request.session.pop("current_index", None)
    request.session.pop("lesson_id", None)
    request.session.pop("elapsed_ms", None)
    return redirect("input")
