from django.shortcuts import render

def home(request):
    return render(request, 'interview/home.html')

def upload_resume(request):
    return render(request, 'interview/upload_resume.html')

def questions(request):
    sample_questions = [
        "Tell me about yourself.",
        "Explain your final year project.",
        "What is Django?",
        "What are your strengths?",
        "Why should we hire you?"
    ]
    return render(request, 'interview/questions.html', {'questions': sample_questions})

def upload_response(request):
    return render(request, 'interview/upload_response.html')

def report(request):
    sample_report = {
        'fluency_score': 80,
        'grammar_score': 75,
        'clarity_score': 82,
        'conciseness_score': 70,
        'body_language_score': 78,
        'overall_score': 77,
        'strengths': 'Good communication and confidence.',
        'weaknesses': 'Answers were slightly lengthy.',
        'suggestions': 'Keep answers short, clear and direct.',
        'final_feedback': 'Overall performance was good. With more concise answers, performance can improve further.'
    }
    return render(request, 'interview/report.html', {'report': sample_report})