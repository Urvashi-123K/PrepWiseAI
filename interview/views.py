from django.shortcuts import render, redirect, get_object_or_404
from .models import Resume
from .utils import extract_text_from_pdf, generate_interview_questions


def home(request):
    return render(request, 'interview/home.html')


def upload_resume(request):
    if request.method == 'POST':
        file = request.FILES.get('file')
        title = request.POST.get('title')
        round_type = request.POST.get('round_type')

        if not file:
            return render(request, 'interview/upload_resume.html', {
                'error': 'Please select a file'
            })

        resume = Resume.objects.create(
            title=title,
            file=file,
            round_type=round_type
        )

        text = extract_text_from_pdf(resume.file.path)
        questions = generate_interview_questions(text, round_type)

        resume.extracted_text = text
        resume.questions = "\n".join(questions)
        resume.save()

        return redirect('questions', resume_id=resume.id)

    return render(request, 'interview/upload_resume.html')


def questions(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    questions_list = resume.questions.split("\n") if resume.questions else []

    return render(request, 'interview/questions.html', {
        'resume': resume,
        'questions': questions_list
    })


def upload_response(request):
    return render(request, 'interview/upload_response.html')


def report(request):
    return render(request, 'interview/report.html')