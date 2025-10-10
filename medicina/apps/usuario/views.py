from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import TemplateView, UpdateView
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import AuthenticationForm
from.forms import RegistroUsuarioFrom, PerfiUsuarioForm
from .models import Usuario

#registro de usuario

class RegistroUsuarioView(View):
    from_class = RegistroUsuarioFrom
    Template_name = 'usuario/registro.html'

    def get(self,request):
        form= self.form_class()
        return render (request, self.Template_name,{'form:form'})
    
    def post (self, request):
        form =self.form_class(request.Post)
        if form.is_valid():
            usuario= form.save()
            login(request, usuario)
            messages.success(request,f"Bienvenidos {usuario.username}! Tu cuenta ha sido creada exitosamente")
            return redirect ('index')
        return render(request,self.Template_name,{'form': form})
    
class LoginUsuarioView(View):
    template_name = 'usuario/login.html'

    def get(self,requet):
        form = AuthenticationForm()
        
        form.fields['username'].label = 'usuario'
        form.fields['username'].widget.attrs.update({'class':'input-text', 'id': 'id_username', 'placeholder':'usuario'})
        form.fields['password'].widget.attrs.update({'class':'input-text','id': 'id_password', 'placeholde': 'contraseña'})
        return render(requet,self.template_name,{'form': form})
    
    def post (self,request):
        form=AuthenticationForm()

        form.fields['username'].label='usuario'
        form.fields['username'].widget.attrs.update({'class': 'input-text','id':'id_username','plachelder':'usuario'})
        form.fields['password'].widget.attrs.update({'class':'input-text','id':'id_password','placeholder':'contraseña'})

        if form.is_valid():
            usuario = form.get_user()
            login(request,usuario)
            messages.success(request,f"Bienvenidos{usuario.username}")
            return redirect('index')
        else:
            messages.error(request,"usuario o contraseña incorrecta")

        return render(request,self.template_name,{'form':form})
    
class PerfilDetalleView(LoginRequiredMixin,TemplateView):
    template_name= 'usuario/perfil.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context ['usuario'] = self.request.user
        return context
    
class PerfilUsuarioView(LoginRequiredMixin,UpdateView):
       model = Usuario
       form_class = PerfiUsuarioForm
       template_name = 'usuario/editar_perfil.html'
       success_url = reverse_lazy('usuario:perfil')

       def get_object(self, queryset = None):
           return self.request.user
       
       def form_invalid(self, form):
           messages.success(self.request,"perfil actualizado correctamente")
           return super().form_valid(form)
       
class EliminarUauarioView(LoginRequiredMixin,View):
         def get(self,request):
              return render (request,'usuario/eliminar_perfil.html')
         def post(self,request):
              usuario = request.user
              logout(request)
              usuario.delete()
              messages.success(request,"Tu cuenta fue eliminada.")
              return redirect('index')


     
