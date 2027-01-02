"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.failedCheckChildModeEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckChildModeEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckChildModeEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckChildModeEquality
    target = ChildModeTarget()
    mothers = (ChildModeComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "childModeComparisonError",
        "event": "failed check child mode equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check child mode equality error",
        "classDescription": "class contained all basic information/functinality of a failed check child mode equality error"
    }
