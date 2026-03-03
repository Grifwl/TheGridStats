from datetime import datetime, timedelta
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from tzlocal import get_localzone
from dotenv import load_dotenv
import os

from application.use_cases.calculate_statistics_difference import CalculateStatisticsDifferenceUseCase
from infrastructure.adapters.game_api_statistics_adapter import GameApiStatisticsAdapter
from infrastructure.mappers.api_statistics_mapper import ApiStatisticsMapper

load_dotenv()


def format_number(n: int | float) -> str:
    """Format number with space as thousands separator"""
    return f"{n:_}".replace('_', ' ')


def get_timezone() -> tuple[ZoneInfo, str]:
    """
    Resolves the timezone to use in the following order:
    1. TIMEZONE variable from .env file
    2. System timezone
    3. UTC as fallback

    Returns a tuple with the ZoneInfo object and a message indicating the source.
    """
    # 1. Try .env
    tz_env = os.getenv('TIMEZONE')
    if tz_env:
        try:
            tz = ZoneInfo(tz_env)
            return tz, f"Timezone from .env: {tz_env}"
        except ZoneInfoNotFoundError:
            print(f"  Warning: '{tz_env}' is not a valid timezone. Trying system timezone...")

    # 2. Try system timezone
    try:
        tz = get_localzone()
        tz_name = str(tz)
        return tz, f"Timezone from system: {tz_name}"
    except Exception:
        pass

    # 3. Fallback to UTC
    return ZoneInfo('UTC'), "Timezone: UTC (fallback)"


def parse_date(prompt: str, is_end_date: bool, example: str, timezone: ZoneInfo) -> datetime:
    """
    Asks the user for a date and converts it to a timezone-aware datetime.

    If no time is specified:
    - Start date defaults to 00:00
    - End date defaults to 23:59
    """
    DATE_FORMATS = [
        ('%Y-%m-%d %H:%M', False),
        ('%Y-%m-%d', True),
    ]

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

                return parsed.replace(tzinfo=timezone)

            except ValueError:
                continue

        print(f"  Invalid format. Valid examples: {example}")


def main():
    # Resolve timezone
    timezone, tz_message = get_timezone()

    # Configuration
    adapter = GameApiStatisticsAdapter(
        api_key=os.getenv('API_KEY'),
        base_url=os.getenv('API_BASE_URL'),
        mapper=ApiStatisticsMapper()
    )

    use_case = CalculateStatisticsDifferenceUseCase(
        statistics_repository=adapter
    )

    # Dynamic example dates
    example_end = datetime.now(tz=timezone).strftime('%Y-%m-%d')
    example_start = (datetime.now(tz=timezone) - timedelta(days=6)).strftime('%Y-%m-%d')
    example_times = f"'{example_start}' or '{example_end} 08:00'"

    # Ask for dates
    print(f"{tz_message}")
    print()
    print("Date format: YYYY-MM-DD or YYYY-MM-DD HH:MM")
    print(f"Examples: {example_times}")
    print()

    start_date = parse_date("Start date: ", is_end_date=False, example=example_times, timezone=timezone)
    end_date = parse_date("End date:   ", is_end_date=True, example=example_times, timezone=timezone)

    # Execute
    result = use_case.execute(
        start_date=start_date,
        end_date=end_date
    )

    # Show results
    print()
    print(f"Period: {start_date} → {end_date}")
    print(f"Initial statistics: {result.initial.date.astimezone(timezone)}")
    print(f"Final statistics:   {result.final.date.astimezone(timezone)}")
    print()
    print("Changes:")
    for stat, value in result.get_changes().items():
        print(f"  {stat}: +{format_number(value)}")


if __name__ == "__main__":
    main()
