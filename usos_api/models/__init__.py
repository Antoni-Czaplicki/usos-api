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
from .exam import ExamSlot, ExamGroup, AdmissionCondition, Exam, ExaminationSession
from .course_test import (
    StudentPoints,
    StudentTestGrade,
    TaskNodeDetails,
    FolderNodeDetails,
    GradeNodeDetails,
    CourseTestNode,
    CourseTest,
)
from .registration import (
    RegistrationRoundCourse,
    TokenRegistration,
    TokenRegistrationRound,
    TokenRegistrationCourse,
)
from .thesis import Thesis, ThesisMatch, DiplomaExamReport
from .survey import SurveyAnswer, SurveyQuestion, Survey
from .placement_test import PlacementTest, PlacementTestResult
from .payment import (
    BankAccount,
    Currency,
    Installment,
    InstallmentPlan,
    Payment,
    PaymentType,
    Remittance,
)
from .card import Card, MobileCardOrder, MobileCard
from .document import Document
from .news import ArticleCategory, ArticleEvent, Article, ArticleMatch
from .calendar import CalendarEvent
from .guide import GuideEntry, GuidePage, GuideChapter
from .user_group import PrimaryGroup, CustomGroup
from .mail import (
    MessageAttachment,
    InstitutionalAddress,
    Message,
    MessageRecipient,
    RecipientsGroup,
)
from .meeting import (
    MeetingReason,
    Meeting,
    MeetingDate,
    MeetingNote,
    MeetingParticipant,
)
from .committee import CommitteeFunction, CommitteeMember, Committee
from .preference import PreferenceItem, Preference
from .notification import EventSubscription, NotificationChannel, Statement

from .attendance import (
    AttendanceRegistrationConfig,
    AttendanceQRCode,
    AttendanceList,
    Attendance,
    AttendanceSummary,
    StudentAttendance,
)
from .housing import (
    AllocationPeriod,
    DormitoryRoomType,
    ResidentType,
    Dormitory,
    DormitoryRoom,
    DormitoryAssignment,
    DormitoryResidence,
)
from .slip import (
    SlipTrigger,
    SlipQuestion,
    SlipTemplateStats,
    SlipTemplate,
    SlipItem,
    Slip,
    SlipUserRole,
    SlipUserRoles,
    SlipTemplateMatch,
)
from .mobility import (
    MobilityLanguage,
    MobilityPointsType,
    MobilityChangeReason,
    MobilityInstitution,
    MobilityExternalUser,
    LearningAgreementApproval,
    LearningAgreementComponent,
    LearningAgreementVersion,
    MobilityDecisionPoints,
    MobilityDecisionCourse,
    ExternalCourseUnit,
    ExternalCourse,
    MobilityDecision,
    LearningAgreement,
    Mobility,
    MobilityCourseMatch,
)
from .file import SharedFile
from .consumer import MobileUSOSConfig
from .card import CardData
from .programme import FacultyPermission
from .mail import CaseCategory, CaseAddress, MailingStatus
from .meeting import MeetingNoteContent
from .course_test import NodeStats, AlgorithmResult, NodePoints, NodeGrade
from .notification import (
    NotificationSchedule,
    EventTypeSchedule,
    EventType,
    DistributionChannel,
    EventPreference,
    EventChannelPreference,
    EventChannel,
    NotifierStatus,
    RegisteredDevice,
)

# Fix for circular imports
CourseAttribute.model_rebuild()
CourseUnit.model_rebuild()
CourseEdition.model_rebuild()
ClassGroup.model_rebuild()
Grade.model_rebuild()
Group.model_rebuild()
Room.model_rebuild()
CourseTestNode.model_rebuild()
GuideEntry.model_rebuild()
GuidePage.model_rebuild()
Dormitory.model_rebuild()
DormitoryAssignment.model_rebuild()
EventType.model_rebuild()
EventPreference.model_rebuild()
DistributionChannel.model_rebuild()
MobilityInstitution.model_rebuild()
MobilityDecision.model_rebuild()
LearningAgreement.model_rebuild()
Mobility.model_rebuild()
SlipItem.model_rebuild()
Slip.model_rebuild()

__all__ = [
    "AttendanceRegistrationConfig",
    "AttendanceQRCode",
    "AttendanceList",
    "Attendance",
    "AttendanceSummary",
    "StudentAttendance",
    "AllocationPeriod",
    "DormitoryRoomType",
    "ResidentType",
    "Dormitory",
    "DormitoryRoom",
    "DormitoryAssignment",
    "DormitoryResidence",
    "SlipTrigger",
    "SlipQuestion",
    "SlipTemplateStats",
    "SlipTemplate",
    "SlipItem",
    "Slip",
    "SlipUserRole",
    "SlipUserRoles",
    "SlipTemplateMatch",
    "MobilityLanguage",
    "MobilityPointsType",
    "MobilityChangeReason",
    "MobilityInstitution",
    "MobilityExternalUser",
    "LearningAgreementApproval",
    "LearningAgreementComponent",
    "LearningAgreementVersion",
    "MobilityDecisionPoints",
    "MobilityDecisionCourse",
    "ExternalCourseUnit",
    "ExternalCourse",
    "MobilityDecision",
    "LearningAgreement",
    "Mobility",
    "MobilityCourseMatch",
    "SharedFile",
    "MobileUSOSConfig",
    "CardData",
    "FacultyPermission",
    "CaseCategory",
    "CaseAddress",
    "MailingStatus",
    "MeetingNoteContent",
    "NodeStats",
    "AlgorithmResult",
    "NodePoints",
    "NodeGrade",
    "NotificationSchedule",
    "EventTypeSchedule",
    "EventType",
    "DistributionChannel",
    "EventPreference",
    "EventChannelPreference",
    "EventChannel",
    "NotifierStatus",
    "RegisteredDevice",
    "EventSubscription",
    "NotificationChannel",
    "Statement",
    "PreferenceItem",
    "Preference",
    "CommitteeFunction",
    "CommitteeMember",
    "Committee",
    "MeetingReason",
    "Meeting",
    "MeetingDate",
    "MeetingNote",
    "MeetingParticipant",
    "MessageAttachment",
    "InstitutionalAddress",
    "Message",
    "MessageRecipient",
    "RecipientsGroup",
    "PrimaryGroup",
    "CustomGroup",
    "GuideEntry",
    "GuidePage",
    "GuideChapter",
    "CalendarEvent",
    "ArticleCategory",
    "ArticleEvent",
    "Article",
    "ArticleMatch",
    "Document",
    "Card",
    "MobileCardOrder",
    "MobileCard",
    "Installment",
    "InstallmentPlan",
    "Payment",
    "PaymentType",
    "Remittance",
    "BankAccount",
    "Currency",
    "PlacementTest",
    "PlacementTestResult",
    "SurveyAnswer",
    "SurveyQuestion",
    "Survey",
    "Thesis",
    "ThesisMatch",
    "DiplomaExamReport",
    "RegistrationRoundCourse",
    "TokenRegistration",
    "TokenRegistrationRound",
    "TokenRegistrationCourse",
    "StudentPoints",
    "StudentTestGrade",
    "TaskNodeDetails",
    "FolderNodeDetails",
    "GradeNodeDetails",
    "CourseTestNode",
    "CourseTest",
    "ExamSlot",
    "ExamGroup",
    "AdmissionCondition",
    "Exam",
    "ExaminationSession",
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
