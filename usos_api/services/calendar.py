from datetime import date

from ..models import CalendarEvent
from .base import Fields, Service


class CalendarService(Service):
    """
    The academic calendar: breaks, holidays, examination sessions.
    """

    async def search_events(
        self,
        faculty_id: str,
        start_date: date,
        end_date: date,
        fields: Fields = None,
    ) -> list[CalendarEvent]:
        """
        Get the events of a faculty in a period.

        USOS API: `calendar/search <https://apps.usos.pwr.edu.pl/developers/api/services/calendar/#search>`__.

        :param faculty_id: ID of the faculty.
        :param start_date: Only events that end after this day.
        :param end_date: Only events that start before this day, at most one month later.
        :param fields: The fields you want to get.
        :return: The calendar events.
        """
        response = await self.connection.post(
            "services/calendar/search",
            faculty_id=faculty_id,
            start_date=start_date,
            end_date=end_date,
            fields=fields,
        )
        return [CalendarEvent.model_validate(item) for item in response]

    async def get_event(
        self,
        event_id: str,
        fields: Fields = None,
    ) -> CalendarEvent:
        """
        Get an event.

        USOS API: `calendar/calendar_event <https://apps.usos.pwr.edu.pl/developers/api/services/calendar/#calendar_event>`__.

        :param event_id: ID of the event.
        :param fields: The fields you want to get.
        :return: The calendar event.
        """
        response = await self.connection.post(
            "services/calendar/calendar_event", id=event_id, fields=fields
        )
        return CalendarEvent.model_validate(response)
