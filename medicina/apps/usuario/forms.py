from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Usuario 

class RegistroUsuarioFrom(UserCreationForm):
    password1 = forms.ChoiceField(
          label= "contraseña",
           widget= forms.PasswordInput,
           help_text="debe tener al menos 8 caracteres",   
    )
    password2 = forms.CharField(
        label= "confirmar contraseña",
        widget= forms.PasswordInput
    )

class Meta:
    model= Usuario
    fields = ('usernamme', 'first_name', 'email','telefono') 

    def clean_email(self):
        email = self.cleaned_data.get ('meil')
        if Usuario.objects.filter(email=email).exists():
             raise forms.ValidationError("ya existe un usuariocon este correo electronico")
        return email
    
    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError ("las contraseñas no coinciden.")
        return password2
    
class PerfiUsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = ('username', 'first_name','last_name', 'email', 'telefono')

    def clean_email(self):
        email = self.changed_data.get('email')
        if Usuario.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Ya existe un usuario con este correo electronico.")
        return email


        