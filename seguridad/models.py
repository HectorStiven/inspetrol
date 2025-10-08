from django.db import models

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin


class Usuario(AbstractBaseUser, PermissionsMixin):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)
    celular = models.CharField(max_length=15)
    tipoDocumento = models.CharField(max_length=50)
    numeroDocumento  = models.CharField(max_length=50, unique=True)  # Asegúrate de que sea único
    tipoUsuario = models.CharField(max_length=50)
    genero = models.CharField(max_length=20)
    ocupacion = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    correo_electronico = models.EmailField(max_length=255, unique=True)  # Asegúrate de que sea único
    pais = models.CharField(max_length=100)
    departamento = models.CharField(max_length=100)
    municipio = models.CharField(max_length=100)
    codigoPostal = models.CharField(max_length=10)
    direccion = models.CharField(max_length=200)
    nombreFamiliar = models.CharField(max_length=100)
    crearUsuario = models.BooleanField(default=False)
    contrasena = models.CharField(max_length=200)

    USERNAME_FIELD = 'correo_electronico'
    REQUIRED_FIELDS = ['nombres', 'apellidos']

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'
        db_table = 'T001Usuario'