# core/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from .models import Modulo, Diagnostico, Progreso
from django.shortcuts import render
from .models import Progreso
from reportlab.pdfgen import canvas
from django.http import FileResponse
import io

def inicio(request):
    return render(request, 'core/inicio.html')

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'core/registro.html', {'form': form})

def diagnostico(request):
    modulos = Modulo.objects.all()
    if request.method == 'POST':
        for modulo in modulos:
            puntuacion = int(request.POST.get(f'modulo_{modulo.id}'))
            Diagnostico.objects.create(usuario=request.user, modulo=modulo, puntuacion=puntuacion)

            # Recomendación si puntaje es bajo
            if puntuacion < 3:
                Progreso.objects.get_or_create(usuario=request.user, modulo=modulo)
        return redirect('panel_progreso')
    return render(request, 'core/diagnostico.html', {'modulos': modulos})

def panel_progreso(request):
    progreso = Progreso.objects.filter(usuario=request.user)
    return render(request, 'core/panel_progreso.html', {'progreso': progreso}) 

def tutor(request):
    respuesta = ""
    if request.method == 'POST':
        pregunta = request.POST.get('pregunta', '').lower()
        if "certificado" in pregunta:
            respuesta = "Recibirás tu certificado cuando completes todos los módulos asignados."
        elif "seguridad" in pregunta:
            respuesta = "La seguridad digital es crucial. Te recomendamos el módulo de seguridad digital."
        else:
            respuesta = "Lo siento, no entendí tu pregunta. Intenta de nuevo."
    return render(request, 'core/tutor.html', {'respuesta': respuesta})

def generar_certificado(request):
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer)
    p.drawString(100, 750, "Certificado de Competencias Digitales")
    p.drawString(100, 730, f"Otorgado a: {request.user.username}")
    p.drawString(100, 710, "Por completar exitosamente los módulos asignados.")
    p.showPage()
    p.save()
    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename='certificado.pdf')