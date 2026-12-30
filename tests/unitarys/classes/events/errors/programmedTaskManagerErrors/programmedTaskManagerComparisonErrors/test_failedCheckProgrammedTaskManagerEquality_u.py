"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.failedCheckProgrammedTaskManagerEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProgrammedTaskManagerEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskManagerEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProgrammedTaskManagerEquality
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskManagerComparisonError",
        "event": "failed check programmed task manager equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task manager equality error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task manager equality error"
    }
