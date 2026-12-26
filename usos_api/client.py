import json
import os
import ssl
from typing import Any

from .connection import USOSAPIConnection
from .helper import APIHelper
from .installation import Installation, full_method_name
from .logger import get_logger
from .services import (
    APIDocumentationService,
    APIServerService,
    BuildingService,
    CalendarService,
    CardService,
    CommitteeService,
    CourseService,
    CourseTestService,
    DocumentService,
    ExamReportService,
    ExamService,
    FacultyService,
    GradeService,
    GroupService,
    GuideService,
    MailService,
    MeetingService,
    NewsService,
    NotificationService,
    PaymentService,
    PlacementTestService,
    PreferenceService,
    ProgrammeService,
    RegistrationService,
    SurveyService,
    TermService,
    ThesisService,
    TimetableService,
    UserGroupService,
    UserService,
    AttendanceService,
    HousingService,
    SlipService,
    MobilityService,
    FileService,
)
from .transport import DEFAULT_TIMEOUT

_LOGGER = get_logger("USOSClient")


class USOSClient:
    """
    A client for the USOS API.

    :var UserService user_service: The user service.
    :var GroupService group_service: The group service.
    :var APIServerService api_server_service: The API server service.
    :var APIDocumentationService api_documentation_service: The API documentation service.
    :var CourseService course_service: The course service.
    :var TermService term_service: The term service.
    :var GradeService grade_service: The grade service.
    :var ExamReportService exam_report_service: The exam report service.
    :var RegistrationService registration_service: The registration service.
    :var ProgrammeService programme_service: The programme service.
    :var TimetableService timetable_service: Timetables of people, rooms, groups and courses.
    :var FacultyService faculty_service: Faculties and other units of the university.
    :var BuildingService building_service: Buildings, rooms and phone numbers of the university.
    :var ExamService exam_service: Exams for which students register, with their groups and time slots.
    :var CourseTestService course_test_service: Course tests: the points and grades that students get during a course.
    :var ThesisService thesis_service: Theses and the reports of diploma exams.
    :var SurveyService survey_service: Surveys about courses and lecturers.
    :var PlacementTestService placement_test_service: Placement tests, for example in foreign languages.
    :var PaymentService payment_service: Payments of the current user.
    :var CardService card_service: ID cards of the current user, also those in the mObywatel application.
    :var DocumentService document_service: Official documents sent to the current user, for example decisions.
    :var NewsService news_service: News of the university.
    :var CalendarService calendar_service: The academic calendar: breaks, holidays, examination sessions.
    :var GuideService guide_service: The guide of the university: chapters with pages and entries.
    :var UserGroupService user_group_service: Groups of people: those that USOS makes itself and those that users make for their e-mails.
    :var MailService mail_service: E-mails written in USOSmail by the current user. Received e-mails are not in USOS.
    :var MeetingService meeting_service: Meetings for which students sign up, for example office hours.
    :var CommitteeService committee_service: Committees of the university.
    :var PreferenceService preference_service: Preferences of the current user in USOS.
    :var NotificationService notification_service: Events that the API sends to the server of an application, and messages of the university to its users.
    :var AttendanceService attendance_service: Attendance lists. The whole module is in beta, and some universities have an older version of it.
    :var HousingService housing_service: Dormitories. Everything about rooms and residents needs a user who administers a dormitory.
    :var SlipService slip_service: Electronic slips, for example the clearance slip at the end of studies. The whole module is in beta.
    :var MobilityService mobility_service: Studies at other universities: exchanges, learning agreements and the decisions about what is recognised afterwards.
    :var FileService file_service: Files that are kept in USOS API, for example the documents of the user.

    :ivar USOSAPIConnection connection: The connection to the USOS API, used for making requests.
    """

    def __init__(
        self,
        api_base_address: str | Installation,
        consumer_key: str,
        consumer_secret: str,
        trust_env: bool = False,
        *,
        timeout: float | None = DEFAULT_TIMEOUT,
        ssl_context: ssl.SSLContext | None = None,
    ) -> None:
        """
        Initialize the USOS API client.

        :param api_base_address: The base address of the USOS API, for example ``https://apps.usos.edu.pl/``, or the description of the server, see :meth:`detect_installation`.
        :param consumer_key: Consumer key obtained from the USOS API.
        :param consumer_secret: Consumer secret obtained from the USOS API.
        :param trust_env: Whether to trust the environment variables for the connection, see https://docs.aiohttp.org/en/stable/client_reference.html#aiohttp.ClientSession for more information.
        :param timeout: The time in seconds after which a request is given up, None for no limit.
        :param ssl_context: Your own settings for checking the certificate of the server. Without them the authorities of the computer and of certifi are accepted.
        """
        self.connection = USOSAPIConnection(
            api_base_address,
            consumer_key,
            consumer_secret,
            trust_env,
            timeout=timeout,
            ssl_context=ssl_context,
        )
        self.user_service = UserService(self.connection)
        self.group_service = GroupService(self.connection)
        self.course_service = CourseService(self.connection)
        self.term_service = TermService(self.connection)
        self.grade_service = GradeService(self.connection)
        self.exam_report_service = ExamReportService(self.connection)
        self.api_server_service = APIServerService(self.connection)
        self.api_documentation_service = APIDocumentationService(self.connection)
        self.registration_service = RegistrationService(self.connection)
        self.programme_service = ProgrammeService(self.connection)
        self.timetable_service = TimetableService(self.connection)
        self.faculty_service = FacultyService(self.connection)
        self.building_service = BuildingService(self.connection)
        self.exam_service = ExamService(self.connection)
        self.course_test_service = CourseTestService(self.connection)
        self.thesis_service = ThesisService(self.connection)
        self.survey_service = SurveyService(self.connection)
        self.placement_test_service = PlacementTestService(self.connection)
        self.payment_service = PaymentService(self.connection)
        self.card_service = CardService(self.connection)
        self.document_service = DocumentService(self.connection)
        self.news_service = NewsService(self.connection)
        self.calendar_service = CalendarService(self.connection)
        self.guide_service = GuideService(self.connection)
        self.user_group_service = UserGroupService(self.connection)
        self.mail_service = MailService(self.connection)
        self.meeting_service = MeetingService(self.connection)
        self.committee_service = CommitteeService(self.connection)
        self.preference_service = PreferenceService(self.connection)
        self.notification_service = NotificationService(self.connection)
        self.attendance_service = AttendanceService(self.connection)
        self.housing_service = HousingService(self.connection)
        self.slip_service = SlipService(self.connection)
        self.mobility_service = MobilityService(self.connection)
        self.file_service = FileService(self.connection)

        self.helper = APIHelper(self)

    async def __aenter__(self) -> "USOSClient":
        """
        Enter the client.

        :return: The client.
        """
        await self.open()
        return self

    async def __aexit__(self, exc_type: Any, exc_value: Any, traceback: Any) -> None:
        """
        Exit the client.

        :param exc_type: The exception type.
        :param exc_value: The exception value.
        :param traceback: The traceback.
        """
        await self.close()

    async def close(self) -> None:
        """
        Close the client.
        """
        await self.connection.close()

    async def open(self) -> None:
        """
        Open the client.
        """
        await self.connection.open()

    @property
    def installation(self) -> Installation:
        """What is known about the server. It is only the address until somebody asks or tells the client."""
        return self.connection.installation

    async def detect_installation(self) -> Installation:
        """
        Ask the server for its version and its methods, and remember the answer.

        This takes two requests and needs no access token. Afterwards a method that the server does not have raises
        :class:`~usos_api.exceptions.MethodNotAvailableException` without a request. Save the result with
        :meth:`Installation.save() <usos_api.installation.Installation.save>` and make the next client with
        it, ``USOSClient(Installation.load(file), consumer_key, consumer_secret)``, so that the server is asked only once.

        USOS API: `apisrv/installation <https://apps.usos.pwr.edu.pl/developers/api/services/apisrv/#installation>`__.
        USOS API: `apiref/method_index <https://apps.usos.pwr.edu.pl/developers/api/services/apiref/#method_index>`__.

        :return: The description of the server.
        """
        about = await self.connection.post(
            "services/apisrv/installation",
            fields=["institution_name", "machine_version"],
        )
        index = await self.connection.post("services/apiref/method_index")
        name = about["institution_name"] or {}
        self.connection.installation = Installation(
            base_url=self.connection.base_address,
            name=name.get("en") or name.get("pl"),
            version=about["machine_version"],
            methods=frozenset(method["name"] for method in index),
        )
        return self.connection.installation

    async def call(self, method: str, /, **params: Any) -> Any:
        """
        Call any method of the USOS API, also one that has no function in this library.

        The `reference <https://apps.usos.pwr.edu.pl/developers/api/>`_ lists the methods with their parameters. Booleans,
        dates, lists and dictionaries are written the way the API expects them, parameters that are None are left out::

            await client.call("tt/student", start=date.today(), days=3, fields=["start_time", "name"])

        :param method: The name of the method, for example ``tt/student``.
        :param params: The parameters of the method.
        :return: The answer as it came: dictionaries, lists, text and numbers.
        """
        return await self.connection.post(full_method_name(method), **params)

    async def download(self, method: str, /, **params: Any) -> bytes:
        """
        Call a method of the USOS API that answers with a file instead of JSON, for example ``tt/upcoming_ical``.

        :param method: The name of the method.
        :param params: The parameters of the method.
        :return: The content of the file.
        """
        return await self.connection.download(full_method_name(method), **params)

    def set_scopes(self, scopes: list[str]) -> None:
        """
        Set the scopes for the client.

        :param scopes: The scopes to set.
        """
        self.connection.auth_manager.SCOPES = "|".join(scopes)

    def add_scope(self, scope: str) -> None:
        """
        Add a scope to the client.

        :param scope: The scope to add.
        """
        self.connection.auth_manager.SCOPES += f"|{scope}"

    def remove_scope(self, scope: str) -> None:
        """
        Remove a scope from the client.

        :param scope: The scope to remove.
        """
        self.connection.auth_manager.SCOPES = "|".join(
            [s for s in self.connection.auth_manager.SCOPES.split("|") if s != scope]
        )

    async def authorize(
        self,
        verifier: str,
        request_token: str | None = None,
        request_token_secret: str | None = None,
    ) -> tuple[str, str]:
        """
        Authorize the client with verifier and optionally token and token secret.

        Parameters `token` and `token_secret` can be useful when you create a new client instance and want to authorize it with the token and secret obtained from another client instance.

        :param verifier: The verifier to authorize the client with.
        :param request_token: The OAuth token obtained from the previous step.
        :param request_token_secret: The OAuth token secret obtained from the previous step.
        :return: The access token and secret.
        """
        return await self.connection.auth_manager.authorize(
            verifier, request_token, request_token_secret
        )

    async def get_authorization_url(
        self, callback_url: str = "oob", confirm_user: bool = False
    ) -> str:
        """
        Get the URL to authorize the client.

        :param callback_url: The URL to redirect to after authorization, leave as "oob" for pin-based authorization.
        :param confirm_user: Whether to confirm the user before authorizing the client.
        :return: The URL to authorize the client.
        """
        return await self.connection.auth_manager.get_authorization_url(
            callback_url, confirm_user
        )

    def load_access_token(self, access_token: str, access_token_secret: str) -> None:
        """
        Load the access token and secret into the client.

        :param access_token: The access token.
        :param access_token_secret: The access token secret.
        """
        self.connection.auth_manager.load_access_token(
            access_token, access_token_secret
        )

    def load_access_token_from_json(self, json_data: dict[str, str]) -> None:
        """
        Load the access token and secret from a JSON object.

        :param json_data: The JSON object containing the access token and secret.
        """
        try:
            access_token = json_data["access_token"]
            access_token_secret = json_data["access_token_secret"]
        except KeyError:
            raise ValueError("Invalid JSON data.")
        self.load_access_token(access_token, access_token_secret)

    async def load_access_token_from_file(
        self, file_path: str = "usos_api_access_token.json"
    ) -> None:
        """
        Load the access token and secret from a JSON file.

        :param file_path: The path to the JSON file.
        """
        if not file_path.endswith(".json"):
            raise ValueError("File must be a JSON file.")
        with open(file_path, "r") as file:
            json_data = json.load(file)
        self.load_access_token_from_json(json_data)

    async def save_access_token_to_file(
        self, file_path: str = "usos_api_access_token.json"
    ) -> None:
        """
        Save the access token and secret to a JSON file that only the current user can read.

        :param file_path: The path to the JSON file.
        """
        if not file_path.endswith(".json"):
            raise ValueError("File must be a JSON file.")
        access_token, access_token_secret = (
            self.connection.auth_manager.get_access_token()
        )
        json_data = {
            "access_token": access_token,
            "access_token_secret": access_token_secret,
        }
        descriptor = os.open(file_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with open(descriptor, "w") as file:
            os.chmod(file_path, 0o600)  # The file may have existed before
            json.dump(json_data, file)

    async def test_connection(self) -> bool:
        """
        Test the connection to the USOS API. The reason of a failure is logged as a warning.

        :return: True if the connection is successful, False otherwise.
        """
        return await self.connection.test_connection()
