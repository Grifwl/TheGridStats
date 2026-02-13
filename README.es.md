# TheGridStats

🌐 [English](README.md) | [Català](README.ca.md)

Herramienta para calcular la variación de estadísticas de [Ingress](https://ingress.com) entre dos fechas, consultando la API de [The Grid](https://the-grid.org).

Dado un rango de fechas, el programa obtiene todas las subidas de estadísticas del período, toma la primera y la última, y muestra la diferencia de cada estadística que haya cambiado.

---

## Requisitos

- Python 3.9 o superior
- Cuenta en [The Grid](https://the-grid.org)
- Clave de API de The Grid (ver siguiente sección)

---

## Obtener la clave de API

1. Accede a [https://the-grid.org/settings](https://the-grid.org/settings)
2. Busca el apartado **DATA EXPORT**
3. Copia tu clave de API

---

## Configuración del fichero `.env`

En la raíz del proyecto, crea un fichero llamado `.env` con el siguiente contenido:

```
API_KEY=tu-clave-aqui
API_BASE_URL=https://the-grid.org/r/export/
TIMEZONE=Europe/Madrid
```

Sustituye `tu-clave-aqui` por la clave obtenida en The Grid.

`TIMEZONE` debe ser un nombre de zona horaria [IANA](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) válido. Algunos ejemplos:

| Zona horaria | Nombre IANA |
|--------------|-------------|
| España, Francia, Italia | `Europe/Madrid` |
| Portugal, UK (invierno) | `Europe/Lisbon` |
| UK | `Europe/London` |
| EE.UU. Este | `America/New_York` |
| EE.UU. Oeste | `America/Los_Angeles` |

Si `TIMEZONE` no está definido o no es válido, el programa intentará usar la zona horaria del sistema. Si tampoco es posible, usará UTC.

> ⚠️ **Importante:** Este fichero contiene tu clave privada. Nunca lo compartas ni lo subas a ningún repositorio.

---

## Instalación y ejecución

### Windows (PowerShell)

**1. Instala Python 3**

Descarga el instalador oficial desde [https://www.python.org/downloads](https://www.python.org/downloads) y ejecútalo.

> ⚠️ **Importante:** Durante la instalación, marca la opción **"Add Python to PATH"** antes de hacer clic en Install.

Verifica que se ha instalado correctamente:
```powershell
python --version
```

**2. Instala Git**

Descarga el instalador oficial desde [https://git-scm.com/download/win](https://git-scm.com/download/win) y ejecútalo con las opciones por defecto.

Verifica que se ha instalado correctamente:
```powershell
git --version
```

**3. Clona el proyecto**
```powershell
git clone https://github.com/Grifwl/TheGridStats.git
cd TheGridStats
```

**4. Crea el entorno virtual**
```powershell
python -m venv .venv
```

**5. Activa el entorno virtual**
```powershell
.venv\Scripts\Activate.ps1
```

> Si obtienes un error de permisos, ejecuta primero:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

**6. Instala las dependencias**
```powershell
pip install -r requirements.txt
```

**7. Crea el fichero `.env`** (ver sección anterior)

**8. Ejecuta el programa**
```powershell
python main.py
```

---

### Linux / WSL (Bash)

**1. Instala Python 3 si no lo tienes**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

Verifica que se ha instalado correctamente:
```bash
python3 --version
```

**2. Instala Git si no lo tienes**
```bash
sudo apt install git
```

Verifica que se ha instalado correctamente:
```bash
git --version
```

**3. Clona el proyecto**
```bash
git clone https://github.com/Grifwl/TheGridStats.git
cd TheGridStats
```

**4. Crea el entorno virtual**
```bash
python3 -m venv .venv
```

**5. Activa el entorno virtual**
```bash
source .venv/bin/activate
```

**6. Instala las dependencias**
```bash
pip install -r requirements.txt
```

**7. Crea el fichero `.env`** (ver sección anterior)

**8. Ejecuta el programa**
```bash
python3 main.py
```

---

## Uso del programa

Al ejecutar el programa, pedirá las fechas de inicio y fin del período:

```
Date format: YYYY-MM-DD or YYYY-MM-DD HH:MM
Examples: '2026-02-07' or '2026-02-13 08:00'

Start date: 2026-02-07
End date:   2026-02-13
```

Las fechas se introducen en **hora local (CET/CEST)**.

Si no se especifica hora:
- La fecha inicial toma las **00:00**
- La fecha final toma las **23:59**

El programa mostrará la variación de todas las estadísticas que hayan cambiado en el período:

```
Period: 2026-02-07 00:00:00+01:00 → 2026-02-13 23:59:59+01:00
Initial statistics: 2026-02-07 08:12:45+01:00
Final statistics:   2026-02-13 07:52:30+01:00

Changes:
  ap: +24479
  lifetime_ap: +24479
  hacks: +29
  drone_hacks: +29
  ...
```

---

## Estructura del proyecto

```
TheGridStats/
├── domain/                  # Lógica de negocio
│   ├── models/
│   │   └── statistics/
│   │       ├── statistics.py
│   │       ├── statistics_history.py
│   │       └── statistics_difference.py
│   └── ports/
│       └── statistics_repository.py
├── application/             # Casos de uso
│   └── use_cases/
│       └── calculate_statistics_difference.py
├── infrastructure/          # Comunicación con la API
│   ├── adapters/
│   │   └── game_api_statistics_adapter.py
│   └── mappers/
│       └── api_statistics_mapper.py
├── tests/                   # Tests automáticos
├── main.py                  # Punto de entrada
├── requirements.txt         # Dependencias
├── .env                     # Clave de API (no incluido en el repositorio)
└── .gitignore
```

---

## Dependencias

| Paquete | Versión mínima | Uso |
|---------|----------------|-----|
| requests | 2.31.0 | Llamadas a la API |
| python-dotenv | 1.0.0 | Lectura del fichero `.env` |
| tzdata | 2024.1 | Zonas horarias en Windows |

---

## Licencia

Proyecto personal de código abierto. Puedes usarlo, modificarlo y compartirlo libremente.