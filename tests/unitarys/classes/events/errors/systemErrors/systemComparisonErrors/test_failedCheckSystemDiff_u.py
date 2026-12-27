"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComparisonErrors.failedCheckSystemDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckSystemDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckSystemDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckSystemDiff
    target = SystemTarget()
    mothers = (SystemComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComparisonError",
        "event": "failed check system diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check system diff error",
        "classDescription": "class contained all basic information/functinality of a failed check system diff error"
    }
