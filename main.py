from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
from dotenv import load_dotenv
import os

from application.use_cases.calculate_statistics_difference import CalculateStatisticsDifferenceUseCase
from infrastructure.adapters.game_api_statistics_adapter import GameApiStatisticsAdapter
from infrastructure.mappers.api_statistics_mapper import ApiStatisticsMapper

load_dotenv()

TIMEZONE = ZoneInfo('Europe/Madrid')

DATE_FORMATS = [
    ('%Y-%m-%d %H:%M', False),   # 2026-02-11 08:00  → amb hora
    ('%Y-%m-%d', True),           # 2026-02-11        → sense hora
]


def parse_date(prompt: str, is_end_date: bool, example: str) -> datetime:
    """
    Demana a l'usuari una data i la converteix a datetime amb timezone.

    Si no s'especifica hora:
    - Data inicial: 00:00
    - Data final:   23:59
    """
    while True:
        user_input = input(prompt).strip()

        for fmt, is_date_only in DATE_FORMATS:
            try:
                parsed = datetime.strptime(user_input, fmt)

                if is_date_only:
                    if is_end_date:
                        parsed = parsed.replace(hour=23, minute=59, second=59)
                    else:
                        parsed = parsed.replace(hour=0, minute=0, second=0)

                return parsed.replace(tzinfo=TIMEZONE)

            except ValueError:
                continue

        print(f"  Format incorrecte. Exemples vàlids: {example}.")


def main():
    # Configuració
    adapter = GameApiStatisticsAdapter(
        api_key=os.getenv('API_KEY'),
        base_url=os.getenv('API_BASE_URL'),
        mapper=ApiStatisticsMapper()
    )

    use_case = CalculateStatisticsDifferenceUseCase(
        statistics_repository=adapter
    )

    # Dates d'exemple dinàmiques
    example_end = datetime.now(tz=TIMEZONE).strftime('%Y-%m-%d')
    example_start = (datetime.now(tz=TIMEZONE) - timedelta(days=6)).strftime('%Y-%m-%d')

    # Demanar dates a l'usuari
    example_times = f"'{example_start}' o '{example_end} 08:00'"
    print("Format de data: AAAA-MM-DD o AAAA-MM-DD HH:MM")
    print(f"Exemples: {example_times}")
    print()

    start_date = parse_date("Data inicial: ", is_end_date=False, example=example_times)
    end_date = parse_date("Data final:   ", is_end_date=True, example=example_times)

    # Executar
    result = use_case.execute(
        start_date=start_date,
        end_date=end_date
    )

    # Mostrar resultats
    print()
    print(f"Període: {start_date} → {end_date}")
    print(f"Estadístiques inicials: {result.initial.date.astimezone(TIMEZONE)}")
    print(f"Estadístiques finals:   {result.final.date.astimezone(TIMEZONE)}")
    print()
    print("Canvis:")
    for stat, value in result.get_changes().items():
        print(f"  {stat}: +{value}")


if __name__ == "__main__":
    main()