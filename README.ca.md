# TheGridStats

🌐 [English](README.md) | [Castellano](README.es.md)

Eina per calcular la variació d'estadístiques d'[Ingress](https://ingress.com) entre dues dates, consultant l'API de [The Grid](https://the-grid.org).

Donat un rang de dates, el programa obté totes les pujades d'estadístiques del període, agafa la primera i l'última, i mostra la diferència de cada estadística que hagi canviat.

---

## Requisits

- Python 3.9 o superior
- Compte a [The Grid](https://the-grid.org)
- Clau d'API de The Grid (veure secció següent)

---

## Obtenir la clau d'API

1. Accedeix a [https://the-grid.org/settings](https://the-grid.org/settings)
2. Busca l'apartat **DATA EXPORT**
3. Copia la teva clau d'API

---

## Configuració del fitxer `.env`

A l'arrel del projecte, crea un fitxer anomenat `.env` amb el contingut següent:

```
API_KEY=la-teva-clau-aqui
API_BASE_URL=https://the-grid.org/r/export/
TIMEZONE=Europe/Madrid
```

Substitueix `la-teva-clau-aqui` per la clau que has obtingut a The Grid.

`TIMEZONE` ha de ser un nom de zona horària [IANA](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones) vàlid. Alguns exemples:

| Zona horària | Nom IANA |
|--------------|----------|
| Espanya, França, Itàlia | `Europe/Madrid` |
| Portugal, UK (hivern) | `Europe/Lisbon` |
| UK | `Europe/London` |
| EUA Est | `America/New_York` |
| EUA Oest | `America/Los_Angeles` |

Si `TIMEZONE` no està definit o no és vàlid, el programa intentarà usar la zona horària del sistema. Si tampoc és possible, farà servir UTC.

> ⚠️ **Important:** Aquest fitxer conté la teva clau privada. Mai el comparteixis ni el pugis a cap repositori.

---

## Instal·lació i execució

### Windows (PowerShell)

**1. Instal·la Python 3**

Descarrega l'instal·lador oficial des de [https://www.python.org/downloads](https://www.python.org/downloads) i executa'l.

> ⚠️ **Important:** Durant la instal·lació, marca l'opció **"Add Python to PATH"** abans de clicar Install.

Comprova que s'ha instal·lat correctament:
```powershell
python --version
```

**2. Instal·la Git**

Descarrega l'instal·lador oficial des de [https://git-scm.com/download/win](https://git-scm.com/download/win) i executa'l amb les opcions per defecte.

Comprova que s'ha instal·lat correctament:
```powershell
git --version
```

**3. Clona el projecte**
```powershell
git clone https://github.com/Grifwl/TheGridStats.git
cd TheGridStats
```

**4. Crea l'entorn virtual**
```powershell
python -m venv .venv
```

**5. Activa l'entorn virtual**
```powershell
.venv\Scripts\Activate.ps1
```

> Si et dona error de permisos, executa primer:
> ```powershell
> Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
> ```

**6. Instal·la les dependències**
```powershell
pip install -r requirements.txt
```

**7. Crea el fitxer `.env`** (veure secció anterior)

**8. Executa el programa**
```powershell
python main.py
```

---

### Linux / WSL (Bash)

**1. Instal·la Python 3 si no el tens**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

Comprova que s'ha instal·lat correctament:
```bash
python3 --version
```

**2. Instal·la Git si no el tens**
```bash
sudo apt install git
```

Comprova que s'ha instal·lat correctament:
```bash
git --version
```

**3. Clona el projecte**
```bash
git clone https://github.com/Grifwl/TheGridStats.git
cd TheGridStats
```

**4. Crea l'entorn virtual**
```bash
python3 -m venv .venv
```

**5. Activa l'entorn virtual**
```bash
source .venv/bin/activate
```

**6. Instal·la les dependències**
```bash
pip install -r requirements.txt
```

**7. Crea el fitxer `.env`** (veure secció anterior)

**8. Executa el programa**
```bash
python3 main.py
```

---

## Ús del programa

En executar el programa, et demanarà les dates d'inici i fi del període:

```
Format de data: AAAA-MM-DD o AAAA-MM-DD HH:MM
Exemples: '2026-02-07' o '2026-02-13 08:00'

Data inicial: 2026-02-07
Data final:   2026-02-13
```

Les dates s'introdueixen en **hora local (CET/CEST)**.

Si no especifiques hora:
- La data inicial s'agafa a les **00:00**
- La data final s'agafa a les **23:59**

El programa mostrarà la variació de totes les estadístiques que hagin canviat en el període:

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

## Estructura del projecte

```
TheGridStats/
├── domain/                  # Lògica de negoci
│   ├── models/
│   │   └── statistics/
│   │       ├── statistics.py
│   │       ├── statistics_history.py
│   │       └── statistics_difference.py
│   └── ports/
│       └── statistics_repository.py
├── application/             # Casos d'ús
│   └── use_cases/
│       └── calculate_statistics_difference.py
├── infrastructure/          # Comunicació amb l'API
│   ├── adapters/
│   │   └── game_api_statistics_adapter.py
│   └── mappers/
│       └── api_statistics_mapper.py
├── tests/                   # Tests automàtics
├── main.py                  # Punt d'entrada
├── requirements.txt         # Dependències
├── .env                     # Clau d'API (no inclòs al repositori)
└── .gitignore
```

---

## Dependències

| Paquet | Versió mínima | Ús |
|--------|---------------|----|
| requests | 2.31.0 | Crida a l'API |
| python-dotenv | 1.0.0 | Lectura del fitxer `.env` |
| tzdata | 2024.1 | Zones horàries a Windows |

---

## Llicència

Projecte personal de codi obert. Pots usar-lo, modificar-lo i compartir-lo lliurement.