"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.failedCheckApplicationDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckApplicationDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckApplicationDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckApplicationDiff
    target = ApplicationTarget()
    mothers = (ApplicationComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationComparisonError",
        "event": "failed check application diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check application diff error",
        "classDescription": "class contained all basic information/functinality of a failed check application diff error"
    }
