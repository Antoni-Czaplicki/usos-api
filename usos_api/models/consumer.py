from .base import USOSModel, Unconfirmed
from datetime import datetime


class Consumer(USOSModel):
    """
    Class representing a consumer.
    """

    described_by = ("apisrv/consumer",)

    name: Unconfirmed[str] | None = None
    url: str | None = None
    email: Unconfirmed[str] | None = None
    date_registered: datetime | None = None
    administrative_methods: list[str] | None = None
    token_scopes: list[str] | None = None
    is_verified: Unconfirmed[bool] | None = None


class MobileUSOSConfig(USOSModel):
    """
    Class representing the settings of Mobile USOS at a university.
    """

    described_by = ("apisrv/mobile_usos_config",)

    contact_email: Unconfirmed[str] | None = None
    usosweb_domain: Unconfirmed[str] | None = None
    enable_grades: Unconfirmed[bool] | None = None
    enable_examreps: Unconfirmed[bool] | None = None
    enable_tests: Unconfirmed[bool] | None = None
    enable_employee_tests: Unconfirmed[bool] | None = None
    enable_timetable: Unconfirmed[bool] | None = None
    enable_calendar: Unconfirmed[bool] | None = None
    enable_groups: Unconfirmed[bool] | None = None
    enable_student_surveys: Unconfirmed[bool] | None = None
    enable_employee_surveys: Unconfirmed[bool] | None = None
    enable_mcards: Unconfirmed[bool] | None = None
    enable_eid: Unconfirmed[bool] | None = None
    enable_payments: Unconfirmed[bool] | None = None
    enable_guide: Unconfirmed[bool] | None = None
    enable_news: Unconfirmed[bool] | None = None
    enable_map: Unconfirmed[bool] | None = None
    enable_buildings: Unconfirmed[bool] | None = None
    enable_qr_scanner: Unconfirmed[bool] | None = None
    enable_theses: Unconfirmed[bool] | None = None
    enable_attendance: Unconfirmed[bool] | None = None
    enable_administrative_docs: Unconfirmed[bool] | None = None
    enable_registrations: Unconfirmed[bool] | None = None
    calendar_hide_links: Unconfirmed[bool] | None = None
    calendar_hide_exam_sessions: Unconfirmed[bool] | None = None
    calendar_hide_breaks: Unconfirmed[bool] | None = None
    calendar_hide_holidays: Unconfirmed[bool] | None = None
    calendar_hide_rector_days: Unconfirmed[bool] | None = None
    calendar_hide_registrations: Unconfirmed[bool] | None = None
    payments_show_accounts_tab: Unconfirmed[bool] | None = None
    eid_show_user_id: Unconfirmed[bool] | None = None
    usos_mail_show_extra_tabs: Unconfirmed[bool] | None = None
    map_show_building_id: Unconfirmed[bool] | None = None
    news_no_faculties_tab: Unconfirmed[bool] | None = None
    enforce_biometric_for_staff: Unconfirmed[str] | None = None
    enforce_biometric_for_all: Unconfirmed[str] | None = None
    nfc_salt: Unconfirmed[str] | None = None
