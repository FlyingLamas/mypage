from django.shortcuts import render
from django.http import HttpResponse
from django.http import HttpResponseNotFound    # This is used to return 404 error
from django.http import HttpResponseRedirect    # This is used to redirect integer months to string months
from django.urls import reverse
from django.template.loader import render_to_string

# Create your views here.
monthly_challenges = {
    "january": "Continue going to gym everyday",
    "february": "Walk for at least 20 minutes every day",
    "march": "Learn Django for 2 hours everyday",
    "april": "Code for 4 hours everyday",
    "may": "Include jumprope sessions in your gym routine",
    "june": "Limit all the social media",
    "july": "Focus more on studies",
    "august": "Try to be more okay with yourself",
    "september": "Not everyone has a supportive upbringing",
    "october": "become good at programming",
    "november": "Start writing about your life, start small",
    "december": "Start a blog and update there what you wrote",
}

def index(request):
    list_items = ""
    months = list(monthly_challenges.keys())
    for month in months:
        capitalzed_month = month.capitalize()
        month_path = reverse("monthly_challenge", args = [month])
        list_items += f"<li><a href=\"{month_path}\">{capitalzed_month}</a></li>"
    
    response_data = f"<ul>{list_items}</ul>"
    return HttpResponse(response_data)


def monthly_challenge_by_number(request, month):    # Remember here the month is in integer form , 1, 2 etc.
    months = list(monthly_challenges.keys())    # This gives a list like series, thus adding list infront to make it one.
    
    if month > len(months):
        return HttpResponseNotFound("Invalid Month")
    
    redirect_month = months[month - 1]      # -1 is used because of 0 indexing used in python
    redirect_path = reverse("monthly_challenge", args = [redirect_month])   # reverse function allows us to build urls dynamically, and not which are hard coded.
    # return HttpResponseRedirect("/challenges/" + redirect_month)    # This will become the new url    ## Initially this line was used
    return HttpResponseRedirect(redirect_path)


def monthly_challenge(request, month):
    try:
        challenge_text = monthly_challenges[month]
        response_data = f"<h1>{challenge_text}</h1>"    # <h1> is html, which is added later, without it we will return plain text. 
    except:
        return HttpResponseNotFound("<h1>This month is not supported</h1>")
    return HttpResponse(response_data)     # You can also include this line within try block, but this works as well.
    # Without html the above return will be HttpResponse(challenge_text)

