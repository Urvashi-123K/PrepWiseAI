from django.shortcuts import render, redirect, get_object_or_404
from .forms import ResumeUploadForm
from .models import Resume
from .utils import extract_text_from_pdf, generate_interview_questions

def home(request):
    return render(request, 'interview/home.html')

def upload_resume(request):
    if request.method == 'POST':
        form = ResumeUploadForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save()

            if resume.file.name.lower().endswith('.pdf'):
                resume.extracted_text = extract_text_from_pdf(resume.file.path)
                questions = generate_interview_questions(resume.extracted_text, resume.round_type)
                resume.questions = "\n".join(questions)
            else:
                resume.extracted_text = "Only PDF files are supported."

            resume.save()
            return redirect('questions', resume_id=resume.id)
    else:
        form = ResumeUploadForm()

    return render(request, 'interview/upload_resume.html', {'form': form})

def questions(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    questions_list = resume.questions.split("\n") if resume.questions else []
    return render(request, 'interview/questions.html', {
        'resume': resume,
        'questions': questions_list
    })