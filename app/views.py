from django.shortcuts import render

# def home(request):
#     return render(request, 'home.html')


import PyPDF2

def home(request):
    if request.method == 'POST':
        resume = request.FILES.get('resume')

        if resume:
            pdf_reader = PyPDF2.PdfReader(resume)
            text = ""

            for page in pdf_reader.pages:
                text += page.extract_text()

            return render(request, 'result.html', {
                'file_name': resume.name,
                'resume_text': text
            })

    return render(request, 'home.html')