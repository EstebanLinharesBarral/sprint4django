from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import *
import datetime
import json

# Create your views here.
def pagina_de_prueba(request):
    return HttpResponse("<h1>Hola buenas tardes</h1>")

def devolver_juegos(request):
    lista = Tjuegos.objects.all()
    respuesta_final = []
    for sql_row in lista:
        diccionario = {}
        diccionario['id'] = sql_row.id,
        diccionario['nombre'] = sql_row.nombre,
        diccionario['url_imagen'] = sql_row.url_imagen,
        diccionario['genero'] = sql_row.genero,
        diccionario['desarrolladora'] = sql_row.desarrolladora
        respuesta_final.append(diccionario)

    return JsonResponse(respuesta_final, safe=False)

def devolver_juegos_por_id(request, id_solicitado):
    juego = Tjuegos.objects.get(id = id_solicitado)
    comentarios = juego.tcomentarios_set.all()
    lista_comentarios = []

    for comentario_row in comentarios:
        comenDic = {
            'id' : comentario_row.id,
            'comentario' : comentario_row.comentario
        }
        lista_comentarios.append(comenDic)

    resultado = {
        'id' : juego.id,
        'nombre' : juego.nombre,
        'url_imagen' : juego.url_imagen,
        'genero' : juego.genero,
        'desarrolladora' : juego.desarrolladora
    }

    return JsonResponse(resultado, json_dumps_params={'ensure_ascii' : True})

@csrf_exempt
def guardar_comentario(request, id_solicitado):
    if request.method != 'POST':
        return None
    
    json_peticion = json.loads(request.body)
    comentario = Tcomentarios()
    comentario.comentario = json_peticion['nuevo_comentario']
    comentario.juego = Tjuegos.objects.get(id = id_solicitado)
    comentario.fecha = datetime.datetime.today()
    comentario.save()
    return JsonResponse({'status' : 'ok'})