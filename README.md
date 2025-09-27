# 📝 Sistema de Notas Personales

Un sistema completo de gestión de notas personales desarrollado con Django que permite a los usuarios crear, editar, eliminar y buscar sus propias notas de forma segura.

## 🚀 Inicio Rápido

### 1. Acceder al sistema
- Abre tu navegador y ve a: **http://127.0.0.1:8000/**
- El sistema te redirigirá automáticamente a la página de login

### 2. Iniciar sesión
Puedes usar cualquiera de estas cuentas predefinidas:

**Superusuario (Administrador):**
- Usuario: `admin`
- Contraseña: `admin123`

**Usuario de prueba:**
- Usuario: `test`
- Contraseña: `test123`

### 3. Crear una nueva cuenta
Si prefieres crear tu propia cuenta:
1. Haz clic en "Regístrate aquí" en la página de login
2. Completa el formulario de registro con:
   - Nombre y apellido
   - Nombre de usuario único
   - Correo electrónico
   - Contraseña segura
3. Inicia sesión con tus nuevas credenciales

## 📋 Guía de Uso Completa

### 🏠 Página Principal (Mis Notas)
Una vez que inicies sesión, verás:
- **Tarjetas de notas** organizadas por fecha de modificación
- **Barra de búsqueda** para encontrar notas específicas
- **Botón "Nueva Nota"** para crear contenido
- **Estadísticas** del total de notas
- **Botones de acción** en cada nota (Ver, Editar, Eliminar)

### ✏️ Crear una Nueva Nota
1. Haz clic en el botón **"Nueva Nota"** (azul, esquina superior derecha)
2. Completa el formulario:
   - **Título**: Un nombre descriptivo para tu nota
   - **Contenido**: El texto principal de la nota
3. Haz clic en **"Guardar Nota"**
4. Serás redirigido a la lista de notas con un mensaje de confirmación

### 👁️ Ver Detalles de una Nota
1. Haz clic en el **ícono del ojo** 👁️ en cualquier nota
2. Verás el contenido completo con:
   - Título y contenido formateado
   - Fecha de creación
   - Fecha de última modificación
   - Botones para editar o eliminar

### ✏️ Editar una Nota Existente
1. Haz clic en el **ícono del lápiz** ✏️ en la nota que quieres editar
2. Modifica el título o contenido según necesites
3. Haz clic en **"Actualizar Nota"**
4. Los cambios se guardarán automáticamente

### 🗑️ Eliminar una Nota
1. Haz clic en el **ícono de la papelera** 🗑️ en la nota que quieres eliminar
2. Aparecerá una página de confirmación mostrando:
   - El contenido de la nota que se eliminará
   - Una advertencia de que la acción no se puede deshacer
3. Haz clic en **"Sí, Eliminar"** para confirmar
4. La nota se eliminará permanentemente

### 🔍 Buscar Notas
1. Usa la **barra de búsqueda** en la página principal
2. Escribe cualquier término que aparezca en:
   - El título de la nota
   - El contenido de la nota
3. Haz clic en el botón de búsqueda o presiona Enter
4. Verás solo las notas que coincidan con tu búsqueda

### 👤 Gestión de Usuario
- **Ver perfil**: Tu nombre aparece en la barra superior
- **Cerrar sesión**: Haz clic en "Cerrar Sesión" en la esquina superior derecha
- **Cambiar de cuenta**: Cierra sesión e inicia con otra cuenta

## 🔒 Características de Seguridad

### Privacidad Total
- **Cada usuario solo ve sus propias notas**
- **No puedes acceder a las notas de otros usuarios**
- **Todas las acciones están protegidas por autenticación**

### Protección de Datos
- **Contraseñas encriptadas** en la base de datos
- **Sesiones seguras** con Django
- **Protección CSRF** en todos los formularios
- **Validación de datos** en el servidor

## 🎨 Interfaz de Usuario

### Diseño Responsive
- **Funciona en móviles, tablets y escritorio**
- **Navegación intuitiva** con iconos claros
- **Colores consistentes** para diferentes acciones:
  - 🔵 Azul: Acciones principales (crear, ver)
  - 🟡 Amarillo: Editar
  - 🔴 Rojo: Eliminar
  - ⚫ Gris: Acciones secundarias

### Mensajes del Sistema
- **Verde**: Operaciones exitosas (nota creada, actualizada, etc.)
- **Azul**: Información general (bienvenida, logout)
- **Rojo**: Errores o advertencias
- **Amarillo**: Confirmaciones importantes

## 🛠️ Panel de Administración

Para administradores del sistema:
- **URL**: http://127.0.0.1:8000/admin/
- **Usuario**: `admin`
- **Contraseña**: `admin123`

**Funciones del panel:**
- Ver todos los usuarios registrados
- Gestionar notas de todos los usuarios
- Estadísticas del sistema
- Configuraciones avanzadas

## 🔧 Solución de Problemas

### ❌ No puedo iniciar sesión
**Posibles causas y soluciones:**
1. **Credenciales incorrectas**
   - Verifica que escribas exactamente: `admin` y `admin123`
   - No incluyas espacios extra
   - Usa minúsculas para el usuario

2. **Problemas de navegador**
   - Limpia la caché: Ctrl+F5
   - Prueba en modo incógnito
   - Verifica que JavaScript esté habilitado

3. **Servidor no funcionando**
   - Verifica que veas "Starting development server" en la terminal
   - Asegúrate de que la URL sea exactamente: http://127.0.0.1:8000/

### ❌ No puedo crear notas
**Soluciones:**
1. **Verifica que estés logueado** - Deberías ver tu nombre en la barra superior
2. **Completa todos los campos** - Título y contenido son obligatorios
3. **Revisa los mensajes de error** - Aparecerán en rojo en la parte superior

### ❌ No veo mis notas
**Posibles causas:**
1. **Estás en la cuenta incorrecta** - Verifica el nombre en la barra superior
2. **Problema de búsqueda** - Haz clic en "Volver a Mis Notas" para ver todas
3. **Notas eliminadas** - Verifica que no las hayas eliminado accidentalmente

### ❌ El servidor no inicia
**Comandos para solucionar:**
```bash
# 1. Activar el entorno virtual
.\venv\Scripts\Activate.ps1

# 2. Verificar que Django esté instalado
pip list | findstr Django

# 3. Iniciar el servidor
python manage.py runserver

# 4. Si hay errores de migración
python manage.py migrate
```

## 📁 Estructura Técnica del Proyecto

```
notas_personales/
├── usuarios/              # Sistema de autenticación
│   ├── forms.py          # Formularios de login/registro
│   ├── views.py          # Vistas de autenticación
│   ├── urls.py           # Rutas de usuarios
│   └── templates/        # Plantillas de login/registro
├── notas/                # Gestión de notas
│   ├── models.py         # Modelo de datos de notas
│   ├── forms.py          # Formularios de notas
│   ├── views.py          # Vistas CRUD de notas
│   ├── urls.py           # Rutas de notas
│   └── templates/        # Plantillas de notas
├── templates/            # Plantillas base
│   └── base.html         # Layout principal
├── notas_personales/     # Configuración del proyecto
│   ├── settings.py       # Configuraciones
│   └── urls.py          # Rutas principales
├── manage.py             # Script de gestión de Django
├── db.sqlite3           # Base de datos SQLite
└── README.md            # Este archivo
```

## 🚀 Características Avanzadas

### Paginación
- **10 notas por página** para mejor rendimiento
- **Navegación** entre páginas en la parte inferior
- **Contador** de páginas actual/total

### Búsqueda Inteligente
- **Búsqueda en tiempo real** por título y contenido
- **Resultados instantáneos** sin recargar la página
- **Contador de resultados** encontrados

### Fechas y Tiempo
- **Fechas en formato español** (dd/mm/yyyy)
- **Horas en formato 24h** (HH:mm)
- **Diferencia entre creación y modificación**

## 📊 Estadísticas del Sistema

En la página principal verás:
- **Total de notas** que has creado
- **Fecha de última modificación** de cada nota
- **Contador de resultados** en búsquedas

## 🎯 Consejos de Uso

### Para Mejor Organización
1. **Usa títulos descriptivos** para encontrar notas fácilmente
2. **Agrupa información relacionada** en una sola nota
3. **Usa la búsqueda** para encontrar contenido específico
4. **Revisa regularmente** y elimina notas obsoletas

### Para Seguridad
1. **Usa contraseñas seguras** al crear cuentas
2. **Cierra sesión** cuando termines de usar el sistema
3. **No compartas tus credenciales** con otros usuarios
4. **Mantén actualizado** el sistema

## 🆘 Soporte

Si encuentras algún problema:
1. **Revisa esta guía** primero
2. **Verifica los mensajes de error** en la interfaz
3. **Revisa los logs del servidor** en la terminal
4. **Reinicia el servidor** si es necesario

---

¡Disfruta usando tu sistema de notas personales! 🎉

**Desarrollado con Django 5.2.6 y Bootstrap 5**
