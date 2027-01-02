"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.failedCheckChildModeDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckChildModeDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckChildModeDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckChildModeDiff
    target = ChildModeTarget()
    mothers = (ChildModeComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "childModeComparisonError",
        "event": "failed check child mode diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check child mode diff error",
        "classDescription": "class contained all basic information/functinality of a failed check child mode diff error"
    }
