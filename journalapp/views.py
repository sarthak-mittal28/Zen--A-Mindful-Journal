from django.shortcuts import render, redirect
from journalapp.models import *
from django.conf import settings
from django.core.mail import send_mail
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
import json
from .models import Conversation

from openai import OpenAI


client = OpenAI(
    api_key="014810ff-1fec-481d-9589-37e3e1890b73",
    base_url="https://api.sambanova.ai/v1",
)


# Create your views here.

def chatbot(request):
    return render(request, 'chatbot.html')

@csrf_exempt
def chat_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get('message', '')

            # Rule based responses
            responses = {
                'hello': "Hi there! How can I help you today?",
                'hi': "Hello! What can I do for you?",
                'time': f"It's {timezone.localtime().strftime('%I:%M %p')}",
            }

            response = None
            for keyword, reply in responses.items():
                if keyword in user_message.lower():
                    response = reply
                    break

            # If no rule match → call SambaNova AI
            if not response:
                completion = client.chat.completions.create(
                    model="Meta-Llama-3.1-8B-Instruct",
                    messages=[
                        {"role": "system", "content": "You are a helpful assistant. Keep answers short."},
                        {"role": "user", "content": user_message}
                    ],
                    max_tokens=150,
                    temperature=0.7,
                )

                response = completion.choices[0].message.content.strip()

            Conversation.objects.create(
                user_input=user_message,
                bot_response=response
            )

            return JsonResponse({
                "response": response,
                "time": timezone.localtime().strftime('%I:%M %p')
            })

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    return JsonResponse({'error': 'Invalid request method'}, status=405)

    
def Homepage(request):
    return render(request, "Homepage.html")

def navbar(request):
    return render(request, "navbar.html")

def footer(request):
    return render(request, "footer.html")

def aboutus(request):
    return render(request, "aboutus.html")

def contact(request):
    return render(request, "contact.html")

def login(request):
    if request.method=="POST":
        email=request.POST.get('e')
        password=request.POST.get('pass')
        if user_register.objects.filter(Email=email, Password=password).exists():
            request.session['email'] = email
            return redirect('/user_profile')
        else:
            return render(request, "login.html", {"msg": "Invalid email or password!"})
    else:
        return render(request, "login.html")

def register(request):
    if request.method=="POST":
        Name=request.POST.get("name")
        Email=request.POST.get("email")
        Password=request.POST.get("password")
        C_pass=request.POST.get("confirm")
        if Password == C_pass:
            if user_register.objects.filter(Email=Email).exists():
                return render(request, "register.html", {"msg": "Email already exists!"})
            else:
                x=user_register()
                x.Name=Name
                x.Email=Email
                x.Password=Password
                x.save()
                return render(request, 'register.html', {"msg": "User registered successfully!"})
        else:
                return render(request, "register.html", {"msg": "Passwords do not match!"})
    else:
     return render(request, "register.html")

def all_faq(request):
    results=faq.objects.all()
    return render(request, "all_faq.html", {"results": results})

def myreviews(request):
    if not request.session.has_key('email'):
        return redirect('/login')
    if request.method=="POST":
        x=reviews()
        x.title=request.POST.get("reviewtitle")
        x.content=request.POST.get("reviewmessage")

        x.save()
        return render(request, "myreviews.html", {"review_msg": "Review submitted successfully!"})
    else:
        return render(request, "myreviews.html")

def user_profile(request):
    if not request.session.has_key('email'):
        return redirect('/login')
    user=user_register.objects.get(Email=request.session.get('email'))
    return render(request, "user_profile.html", {"user": user})

def change_password(request):
    if not request.session.has_key('email'):
        return redirect('/login')
    if request.method=="POST":
        current_password=request.POST.get("current_password")
        new_password=request.POST.get("new_password")
        confirm_new_password=request.POST.get("confirm_new_password")

        user=user_register.objects.get(Email=request.session.get('email'))
        actual_pass = user.Password       
        if actual_pass == current_password:
            if new_password == confirm_new_password:
                user.Password=new_password
                user.save()
                return render(request, "change_password.html", {"message": "Password changed successfully!"})
            else:
                return render(request, "change_password.html", {"message": "New passwords do not match!"})
        else:
            return render(request, "change_password.html", {"message": "Current password is incorrect!"})
    else:
        return render(request, "change_password.html")
    

def edit_profile(request):
  if not request.session.has_key('email'):
        return redirect('/login')
  user=user_register.objects.get(Email=request.session.get('email'))
  if request.method=="POST":
        user.profile_picture = request.POST.get('profile_picture')
        user.Name = request.POST.get('name')
        user.username = request.POST.get('username')
        user.gender = request.POST.get('gender')
        user.dob = request.POST.get('dob')
        user.pincode = request.POST.get('pincode')
        user.country = request.POST.get('country')
        user.age = request.POST.get('age')
        user.Email = request.POST.get('email')
        user.phonenumber = request.POST.get('phonenumber')
        user.address = request.POST.get('address')
        user.bio = request.POST.get('bio')
        user.interests = request.POST.get('interests')
        user.save()
        return redirect('/user_profile')
  else:
    return render(request, "edit_profile.html", {"user": user})
  
def forget_password(request):
    if request.method == "POST":
        email = request.POST.get('email')
        user=user_register.objects.filter(Email=email)
        length=len(user)
        if (length>0):
            password=user[0].Password
            subject="Password Recovery"
            message="Welcome to Zen - A Mindful Journal App Your Password is:" + password
            email_from= settings.EMAIL_HOST_USER
            recipient_list=[email,]
            send_mail(subject, message, email_from, recipient_list)
            msg="Your Password sent to your respective Email Account PLease check your Email"
            return render(request, "forget_password.html" , {'message': msg })
        else:
            return render(request, "forget_password.html" , {'message': "This Email is not registered" })
    else:
      return render(request, "forget_password.html")
 
def sidebar(request):
    return render(request, "sidebar.html")

def logout(request):
    if not request.session.has_key('email'):
        return redirect('/login')
    del request.session['email']
    return redirect('/login')
 
def allcategory(request):
    category=Category.objects.all()
    return render(request, "allcategory.html", {"category" : category})


def addcategory(request):
    category=Category.objects.all()
    if request.method=="POST":
        cat_data=Category()
        cat_data.category_Name= request.POST.get("c")
        cat_data.save()
        return render(request, "allcategory.html", {"category" : category,'message': "Category Added Successfully! You are Good to go to start your journal"})
    else:
       return render(request , "addcategory.html", {"category" : category} )

def delete_cat(request, id):
    c=Category.objects.get(id=id)
    c.delete()
    return redirect("/allcategories")

def editcategory(request, id):
    cat_data = Category.objects.get(id=id)
    if request.method=="POST":
     
     cat_data.category_Name= request.POST.get("name")
     cat_data.save()
     return redirect("/allcategories")
    else:
        print(cat_data)
        return render(request, "editcategory.html",{'cat_data':cat_data})
    
    
def addjournal(request):
    if not request.session.has_key('email'):
      return redirect('/login')
    
    categories = Category.objects.all()
    
    if request.method == "POST":
        user=user_register.objects.get(Email=request.session.get('email'))
        journal=Journal()
        journal.Title = request.POST.get("title")
        journal.Content = request.POST.get("content")
        journal.mood_choices = request.POST.get("mood")
        journal.image = request.FILES.get("image")
        journal.is_favorite = request.POST.get("is_favorite") ==  "on"
        journal.visibility = request.POST.get("visibility", "Private")
        journal.user = user

        
        category_id= request.POST.get("category")
        if category_id:
            journal.category = Category.objects.get(id=category_id)
            
        journal.save()
    
        return render(request, "addjournal.html"  , {'message' : "Your journal is saved! You are good to see it", 'categories':categories})
    
    
    return render(request , "addjournal.html" , {"categories": categories})
    
    
    
def view_journal(request):
    if not request.session.has_key('email'):
        return redirect('/login')
    
    user = user_register.objects.get(Email=request.session.get('email'))
    journals = Journal.objects.filter(user=user).order_by('-created_at')
    
    return render(request, "viewjournal.html", {"journals": journals, "user": user})


def edit_journal(request, id):
    if not request.session.has_key('email'):
        return redirect('/login')
    
    user = user_register.objects.get(Email=request.session.get('email'))
    journal = Journal.objects.get(id=id, user=user)
    categories = Category.objects.all()
    
    if request.method == "POST":
        journal.Title = request.POST.get("title")
        journal.Content = request.POST.get("content")
        journal.mood_choices = request.POST.get("mood")
        journal.visibility = request.POST.get("visibility", "Private")
        
        if request.FILES.get("image"):
            journal.image = request.FILES.get("image")
        
        journal.is_favorite = request.POST.get("is_favorite") == "on"
        
        category_id = request.POST.get("category")
        if category_id:
            journal.category_id = category_id
        else:
            journal.category = None
            
        journal.save()
        return redirect('/viewjournal/')
    
    return render(request, "editjournal.html", {
        "journal": journal, 
        "categories": categories,
        "user": user
    })


def delete_journal(request, id):
    if not request.session.has_key('email'):
        return redirect('/login')
    
    user = user_register.objects.get(Email=request.session.get('email'))
    journal = Journal.objects.get(id=id, user=user)
    journal.delete()
    
    return redirect('/viewjournal/')


def blog_list(request):
    blogs = Blog.objects.all().order_by('-created_at')
    return render(request, "blog.html", {"blogs": blogs})


def blog_detail(request, id):
    blog = Blog.objects.get(id=id)
    all_blogs = Blog.objects.all().order_by('-created_at')[:3]
    return render(request, "blog_detail.html", {"blog": blog, "recent_blogs": all_blogs})

def all_video(request):
    videos= Video.objects.all().order_by('-created_at')
    return render(request, "videos.html", {"videos": videos})

def video_detail(request, id):
    video = Video.objects.get(id=id)
    related_videos = Video.objects.all().order_by('-created_at')[:4]
    return render(request, "video_detail.html", {"video": video, "related_videos": related_videos})

def public_feed(request):
    journals = Journal.objects.filter(visibility='Public').order_by('-created_at')
    return render(request, 'publicfeed.html', {'journals': journals})


def view_public_journal(request, id):
    from django.shortcuts import get_object_or_404
    journal = get_object_or_404(Journal, id=id, visibility='Public')
    return render(request, 'view_public_journal.html', {'journal': journal})


def journal_calendar(request):
    import calendar
    from datetime import date, datetime

    if not request.session.has_key('email'):
        return redirect('/login')

    user = user_register.objects.get(Email=request.session.get('email'))

    # Determine which month/year to display
    today = date.today()
    year  = int(request.GET.get('year',  today.year))
    month = int(request.GET.get('month', today.month))

    # Clamp to valid month range
    if month < 1:
        month = 12; year -= 1
    elif month > 12:
        month = 1; year += 1

    # Fetch all journals for this user in this month
    journals_this_month = Journal.objects.filter(
        user=user,
        created_at__year=year,
        created_at__month=month,
    ).order_by('created_at__day', 'created_at')

    # Build a dict: day_number -> list of journals
    from collections import defaultdict
    journals_by_day = defaultdict(list)
    for j in journals_this_month:
        journals_by_day[j.created_at.day].append(j)

    # Build calendar grid (list of weeks; each week is 7 day-numbers, 0 = empty)
    cal = calendar.monthcalendar(year, month)

    # Stats
    all_journals = Journal.objects.filter(user=user)
    total_entries = all_journals.count()
    days_journaled = all_journals.dates('created_at', 'day').count()

    # Prev / next month links
    prev_month = month - 1 if month > 1 else 12
    prev_year  = year if month > 1 else year - 1
    next_month = month + 1 if month < 12 else 1
    next_year  = year if month < 12 else year + 1

    month_name = calendar.month_name[month]
    day_names  = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']

    # Serialize journal data to JSON for the JS calendar panel
    import json
    journals_json = {}
    for day_num, jlist in journals_by_day.items():
        journals_json[str(day_num)] = [
            {
                'id': j.id,
                'title': j.Title,
                'mood': j.mood_choices or '',
                'category': j.category.category_Name if j.category else '',
                'time': j.created_at.strftime('%H:%M'),
                'visibility': j.visibility,
                'is_favorite': j.is_favorite,
            }
            for j in jlist
        ]

    context = {
        'user': user,
        'year': year,
        'month': month,
        'month_name': month_name,
        'day_names': day_names,
        'cal': cal,
        'journals_by_day': dict(journals_by_day),
        'journals_json': json.dumps(journals_json),
        'today': today,
        'prev_month': prev_month,
        'prev_year': prev_year,
        'next_month': next_month,
        'next_year': next_year,
        'total_entries': total_entries,
        'days_journaled': days_journaled,
        'entries_this_month': journals_this_month.count(),
    }
    return render(request, 'journal_calendar.html', context)