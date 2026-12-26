from .api_documentation import (
    APIMethodIndexItem,
    APIMethodInfo,
    APIModuleInfo,
    Argument,
    AuthOptions,
    DeprecatedInfo,
    ResultField,
    ScopeInfo,
)
from .base import Page, USOSModel
from .consumer import Consumer
from .course import (
    Course,
    CourseAttribute,
    CourseAttribute2,
    CourseAttributeValue,
    CourseEdition,
    CourseEditionConducted,
    CourseUnit,
)
from .exam_report import (
    ExamReport,
    ExamReport2,
    ExamReport2ClassGroup,
    ExamReport2Session,
    ExamReport2StudentGrade,
    ExamReport2UserGrade,
    ExamReportCourse,
    ExamReportCourseUnit,
    ExamReportGradeDistributionItem,
    ExamReportIssuerGrade,
    ExamReportSessionAccess,
    ExamReportType,
    ExternalObject,
    ExamReportSession,
    GradeType,
    GradeValue,
    LegacyCourseEditionExamReport,
    LegacyUserExamReportsByTerm,
    RawUserExamReportsByTerm,
    UserExamReportsByTerm,
    parse_legacy_course_edition_exam_report,
    parse_legacy_user_exam_reports,
    parse_user_exam_reports,
)
from .geo import Building, Location, MarkerStyle, Room, RoomAttribute
from .grade import Grade
from .group import ClassGroup, Group
from .lang_dict import LangDict
from .phone import PhoneNumber, PhoneType
from .programme import (
    Faculty,
    FacultyMatch,
    FacultyPhoneNumber,
    FacultyStats,
    Programme,
    ProgrammeStage,
    StudentProgramme,
)
from .registration import (
    CoursesCart,
    Link,
    Ranking,
    Registration,
    RegistrationCourse,
    RegistrationRound,
    Stage,
)
from .term import Term
from .user import (
    BirthCertificateData,
    Country,
    EmailAccess,
    EmploymentFunction,
    EmploymentPosition,
    ExternalIds,
    Position,
    PostalAddress,
    PreviousName,
    Sex,
    StaffStatus,
    StudentStatus,
    Title,
    User,
)
from .timetable import Activity
from .course import ClassType
from .course import CourseMatch
from .group import CommonGroup
from .programme import ProgrammeMatch
from .grade import CourseEditionGrades
from .user import EmploymentGroup, UserMatch

# Fix for circular imports
CourseAttribute.model_rebuild()
CourseUnit.model_rebuild()
CourseEdition.model_rebuild()
ClassGroup.model_rebuild()
Grade.model_rebuild()
Group.model_rebuild()
Room.model_rebuild()

__all__ = [
    "EmploymentGroup",
    "UserMatch",
    "CourseEditionGrades",
    "ProgrammeMatch",
    "CommonGroup",
    "CourseMatch",
    "ClassType",
    "Activity",
    "ClassGroup",
    "CourseAttribute2",
    "CourseAttributeValue",
    "Building",
    "Location",
    "MarkerStyle",
    "Room",
    "RoomAttribute",
    "PhoneNumber",
    "PhoneType",
    "FacultyPhoneNumber",
    "FacultyStats",
    "Ranking",
    "BirthCertificateData",
    "Country",
    "USOSModel",
    "Page",
    "User",
    "PreviousName",
    "Title",
    "Position",
    "EmploymentPosition",
    "EmailAccess",
    "StaffStatus",
    "StudentStatus",
    "EmploymentFunction",
    "PostalAddress",
    "ExternalIds",
    "StudentProgramme",
    "Programme",
    "ProgrammeStage",
    "Faculty",
    "FacultyMatch",
    "Sex",
    "LangDict",
    "CourseAttribute",
    "CourseEdition",
    "Group",
    "Grade",
    "Course",
    "CourseEditionConducted",
    "ExternalObject",
    "ExamReport2",
    "ExamReport2ClassGroup",
    "ExamReport2Session",
    "ExamReport2StudentGrade",
    "ExamReport2UserGrade",
    "ExamReport",
    "ExamReportCourse",
    "ExamReportCourseUnit",
    "ExamReportGradeDistributionItem",
    "ExamReportIssuerGrade",
    "ExamReportSession",
    "ExamReportSessionAccess",
    "ExamReportType",
    "GradeType",
    "GradeValue",
    "Term",
    "Consumer",
    "CourseUnit",
    "UserExamReportsByTerm",
    "RawUserExamReportsByTerm",
    "LegacyUserExamReportsByTerm",
    "LegacyCourseEditionExamReport",
    "parse_user_exam_reports",
    "parse_legacy_user_exam_reports",
    "parse_legacy_course_edition_exam_report",
    "AuthOptions",
    "Argument",
    "ResultField",
    "DeprecatedInfo",
    "APIMethodInfo",
    "APIMethodIndexItem",
    "APIModuleInfo",
    "ScopeInfo",
    "Registration",
    "RegistrationRound",
    "RegistrationCourse",
    "Stage",
    "Link",
    "CoursesCart",
]
