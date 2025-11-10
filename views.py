from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .models import MensajeContacto

def contacto_view(request):
    #variable bandera 
    mensaje_enviado=False
    if request.method=="POST":
        nombre=request.POST.get("nombre")
        email=request.POST.get("email")
        asunto=request.POST.get("asunto")
        mensaje =request.POST.get("mensaje")

        #guardar ne base de datos ila informacion
        # guardar en base de datos la informacion
        MensajeContacto.objects.create(
            nombre=nombre,
            email=email,
            asunto=asunto,
            mensaje=mensaje
        )
#enviar al correo del admin
        cuerpo= f"""
        Nuevo mensaje desde el formulario de contacto:

        Nombre:{nombre}
        Correo:{email}
        Asunto:{asunto}

        Mensaje:{mensaje}
        """

        send_mail(
            subject=f"Contacto:{asunto or 'Sin asunto'}",
            message=cuerpo,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=['cs7874886@gmail.com']#aca se cambia por el email del admin


        )

        # guardar en base de datos la informacion
        MensajeContacto.objects.create(
            nombre=nombre,
            email=email,
            asunto=asunto,
            mensaje=mensaje
        )

        #enviar correo automatico al usuario
        confirmacion=f"hola{nombre},\n\n Gracias por contactarnos,hemos recibido tu mensaje"
        send_mail(
            subject="confirmacion de contacto",
            message=confirmacion,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email]#aca se cambia por el email del admin
        )
    
        mensaje_enviado = True
    
    return render(request, "contacto.html", {"mensaje_enviado":mensaje_enviado})