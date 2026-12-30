"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskManagerErrors.programmedTaskManagerComparisonErrors.failedCheckProgrammedTaskManagerDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProgrammedTaskManagerDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskManagerDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProgrammedTaskManagerDiff
    target = ProgrammedTaskManagerTarget()
    mothers = (ProgrammedTaskManagerComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskManagerComparisonError",
        "event": "failed check programmed task manager diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task manager diff error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task manager diff error"
    }
