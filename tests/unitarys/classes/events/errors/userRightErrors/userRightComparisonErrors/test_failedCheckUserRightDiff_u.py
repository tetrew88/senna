"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.failedCheckUserRightDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckUserRightDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserRightDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckUserRightDiff
    target = UserRightTarget()
    mothers = (UserRightComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userRightComparisonError",
        "event": "failed check user right diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user right diff error",
        "classDescription": "class contained all basic information/functinality of a failed check user right diff error"
    }
