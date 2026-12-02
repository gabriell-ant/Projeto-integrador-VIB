
from django.shortcuts import render, redirect
from .models import Denuncia, IdentificacaoDenunciante


def inicio(request):
    return render(request, 'denuncias/inicio.html')


def registrar_denuncia(request):
    erros = []

    if request.method == 'POST':
        empresa = request.POST.get('empresa', '').strip()
        categoria = request.POST.get('categoria', '')
        descricao = request.POST.get('descricao', '').strip()
        anonima = request.POST.get('anonima') == 'sim'
        nome = request.POST.get('nome', '').strip()
        email = request.POST.get('email', '').strip()

        categorias_validas = dict(Denuncia.CATEGORIAS)

        if not empresa:
            erros.append('Informe o nome da empresa.')

        if categoria not in categorias_validas:
            erros.append('Selecione uma categoria válida.')

        if not descricao:
            erros.append('Informe a descrição da denúncia.')

        if not anonima and not nome:
            erros.append('Informe seu nome.')

        if not anonima and not email:
            erros.append('Informe seu e-mail.')

        if anonima and (nome or email):
            erros.append('Uma denúncia anônima não deve conter dados de identificação.')

        if not erros:

            denuncia = Denuncia.objects.create(
                empresa=empresa,
                categoria=categoria,
                descricao=descricao,
                anonima=anonima,
            )

            if not anonima:
                IdentificacaoDenunciante.objects.create(
                    denuncia=denuncia,
                    nome=nome,
                    email=email
                )

            return redirect('confirmacao_denuncia')

    return render(request, 'denuncias/registrar.html', {'erros': erros})


def confirmacao_denuncia(request):
    return render(request, 'denuncias/confirmacao.html')