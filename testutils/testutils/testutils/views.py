# # i am created this file in this filder

from django.http import HttpResponse
from django.shortcuts import render

# PIPELINE CONCEPT

def index(request):
    return render(request,'index.html')

def analyze(request): 
    # get the text 
    djtext=request.POST.get('text','default')
    # check box value
    removepunc = request.POST.get('removepunc',"off")
    fullcaps = request.POST.get('fullcaps',"off")
    newlineremover = request.POST.get('newlineremover',"off")
    extraspaceremover = request.POST.get('extraspaceremover',"off")
    charactercounter = request.POST.get('charactercounter',"off")

    if removepunc == "on":
        punctuation =''':()-[]{};'"\,<>.?@!#$%^&*_ //'''
        analyzed = ""
        for char in djtext:
            if char not in punctuation:
                analyzed = analyzed +char

        params = {'purpose':'remove Punctuations','analysed_text':analyzed}
        djtext=analyzed
        # Analyse the text
        # return render(request,'analyze.html',params) 
    # to convert text into uppercase
    if(fullcaps == "on"):
        analyzed=""
        for char in djtext:
            analyzed = analyzed+char.upper()
        params = {'purpose':'Change to Uppercase','analysed_text':analyzed}
        djtext=analyzed
        # Analyse the text
        # return render(request,'analyze.html',params) 
    if(newlineremover == "on"):
        analyzed=""
        for char in djtext:
            if char != "\n" and char != "\r" :
                analyzed = analyzed+char
        params = {'purpose':'Remove new line','analysed_text':analyzed}
        djtext=analyzed
        # Analyse the text
        # return render(request,'analyze.html',params) 
    if extraspaceremover =="on":
        analyzed=""
        for index,char in enumerate(djtext):
            if not(djtext == " " and djtext[index+1]==" "):
                analyzed = analyzed+char
        params = {'purpose':'Remove new line','analysed_text':analyzed}
        djtext=analyzed
        # Analyse the text
        # return render(request,'analyze.html',params) 

    if(removepunc != "on" and newlineremover != "on" and extraspaceremover !="on" and fullcaps != "on" ):
        return HttpResponse("Error.... PLEASE SELECT THE ANY OPERATION")

    return render(request,'analyze.html',params) 

    # if charactercounter =="on":
    #     count = 0
    #     for char in djtext:
    #         count=count+1
        
    #     params = {'purpose':'Character count','analysed_text':count}
    #     # Analyse the text
    #     djtext =analyzed
    #     return render(request,'analyze.html',params) 
    # else:
    #     return HttpResponse("Error CHECK BOX not checked")

