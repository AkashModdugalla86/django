from django.shortcuts import render,redirect
import smtplib #simple mail transport protocol
from email.mime.text import MIMEText #Multipurpose Internet Mail Extensions
def sendMail(request):
    if request.method=="POST":
        receiver=request.POST.get("a")
        body= request.POST.get("b")
        
        sender="akashmoddugalla86@gmail.com"
        password = "pitv auec bbvd nrbf"
        
        message= MIMEText(body)
        message["From"]=sender
        message["To"]=receiver
        message["Subject"]="From Django"
        
        try:
            server=smtplib.SMTP("smtp.gmail.com",587)
            server.starttls()
            server.login(sender,password)
            server.send_message(message)
        except Exception as e:
            print(e)
        finally:
            server.quit()
        return redirect("sendMail_link")
    return render(request,"adminapp/index.html",{"name":"akash"})


