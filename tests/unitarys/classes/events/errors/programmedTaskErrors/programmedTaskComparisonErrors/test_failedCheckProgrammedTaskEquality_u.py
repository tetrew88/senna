"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.programmedTaskErrors.programmedTaskComparisonErrors.failedCheckProgrammedTaskEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckProgrammedTaskEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProgrammedTaskEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckProgrammedTaskEquality
    target = ProgrammedTaskTarget()
    mothers = (ProgrammedTaskComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "programmedTaskComparisonError",
        "event": "failed check programmed task equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check programmed task equality error",
        "classDescription": "class contained all basic information/functinality of a failed check programmed task equality error"
    }
