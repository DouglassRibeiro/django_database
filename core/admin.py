from django.contrib import admin
from .models import MyUser, ProfissionalProfile

# 1. Definimos o "Molde" do Perfil que será embutido
class ProfissionalProfileInline(admin.StackedInline):
    model = ProfissionalProfile
    can_delete = False # Evita que o admin exclua o perfil sem excluir o usuário
    verbose_name_plural = 'Informações do Profissional'
    fk_name = 'user' # Diz ao Django qual chave estrangeira usar para a ligação

# 2. Registramos o Admin do Usuário Principal
@admin.register(MyUser)
class MyUserAdmin(admin.ModelAdmin):
    list_display = ('email', 'role', 'is_active')
    
    # 3. Anexamos o Inline aqui!
    inlines = (ProfissionalProfileInline, )
    
    # Opcional: Organização visual dos campos do MyUser
    fieldsets = (
        ('Credenciais de Acesso', {'fields': ('email', 'password')}),
        ('Permissões e Cargos', {'fields': ('role', 'is_active', 'is_admin')}),
    )