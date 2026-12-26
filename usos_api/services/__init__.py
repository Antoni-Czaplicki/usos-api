from .api_documentation import APIDocumentationService
from .api_server import APIServerService
from .buildings import BuildingService
from .calendar import CalendarService
from .cards import CardService
from .committees import CommitteeService
from .course_tests import CourseTestService
from .courses import CourseService
from .documents import DocumentService
from .exam_reports import ExamReportService
from .exams import ExamService
from .faculties import FacultyService
from .grades import GradeService
from .groups import GroupService
from .guide import GuideService
from .mail import MailService
from .meetings import MeetingService
from .news import NewsService
from .notifications import NotificationService
from .payments import PaymentService
from .placement_tests import PlacementTestService
from .preferences import PreferenceService
from .programmes import ProgrammeService
from .registrations import RegistrationService
from .surveys import SurveyService
from .terms import TermService
from .theses import ThesisService
from .timetable import TimetableService
from .user_groups import UserGroupService
from .users import UserService
from .attendance import AttendanceService
from .housing import HousingService
from .slips import SlipService
from .mobility import MobilityService
from .files import FileService

__all__ = [
    "AttendanceService",
    "HousingService",
    "SlipService",
    "MobilityService",
    "FileService",
    "NotificationService",
    "PreferenceService",
    "CommitteeService",
    "MeetingService",
    "MailService",
    "UserGroupService",
    "GuideService",
    "CalendarService",
    "NewsService",
    "DocumentService",
    "CardService",
    "PaymentService",
    "PlacementTestService",
    "SurveyService",
    "ThesisService",
    "CourseTestService",
    "ExamService",
    "BuildingService",
    "FacultyService",
    "TimetableService",
    "APIDocumentationService",
    "APIServerService",
    "CourseService",
    "ExamReportService",
    "GradeService",
    "GroupService",
    "ProgrammeService",
    "TermService",
    "UserService",
    "RegistrationService",
]
