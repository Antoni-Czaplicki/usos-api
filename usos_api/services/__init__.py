from .api_documentation import APIDocumentationService
from .api_server import APIServerService
from .buildings import BuildingService
from .calendar import CalendarService
from .cards import CardService
from .course_tests import CourseTestService
from .courses import CourseService
from .documents import DocumentService
from .exam_reports import ExamReportService
from .exams import ExamService
from .faculties import FacultyService
from .grades import GradeService
from .groups import GroupService
from .guide import GuideService
from .news import NewsService
from .payments import PaymentService
from .placement_tests import PlacementTestService
from .programmes import ProgrammeService
from .registrations import RegistrationService
from .surveys import SurveyService
from .terms import TermService
from .theses import ThesisService
from .timetable import TimetableService
from .users import UserService

__all__ = [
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
