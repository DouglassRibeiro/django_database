from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

# 1. O Gerenciador (Cria os usuários no banco)
class MyUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('O usuário deve ter um endereço de email')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', MyUser.Roles.ADMIN)

        return self.create_user(email, password, **extra_fields)


# 2. O Modelo Base de Autenticação (Apenas Login e Papel)
class MyUser(AbstractBaseUser, PermissionsMixin):
    
    class Roles(models.TextChoices):
        ADMIN = 'ADMIN', 'Administrador'
        PROFISSIONAL = 'PROFISSIONAL', 'Profissional'
        PACIENTE = 'PACIENTE', 'Paciente'

    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.PACIENTE)
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False) # Necessário para logar no admin.py

    objects = MyUserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = [] # Email e password já são obrigatórios por padrão

    def __str__(self):
        return self.email


# 3. Os Perfis (Dados específicos de cada tipo)
class ProfissionalProfile(models.Model):
    # O related_name permite fazer: user.profissional_profile.especialidade
    user = models.OneToOneField(MyUser, on_delete=models.CASCADE, related_name='profissional_profile')
    
    nome_completo = models.CharField(max_length=255)
    registro_profissional = models.CharField(max_length=50, verbose_name="CRP/CRM")
    especialidade = models.CharField(max_length=100)
    # Link da sala de video (ex: LiveKit) ou horários de agenda poderiam entrar aqui

    def __str__(self):
        return f"Profissional: {self.nome_completo}"


class PacienteProfile(models.Model):
    # O related_name permite fazer: user.paciente_profile.cpf
    user = models.OneToOneField(MyUser, on_delete=models.CASCADE, related_name='paciente_profile')
    
    nome_completo = models.CharField(max_length=255)
    cpf = models.CharField(max_length=14, unique=True)
    data_nascimento = models.DateField()

    def __str__(self):
        return f"Paciente: {self.nome_completo}"