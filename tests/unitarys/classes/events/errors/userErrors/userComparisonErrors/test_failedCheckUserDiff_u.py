"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.failedCheckUserDiff import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckUserDiff_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserDiff

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckUserDiff
    target = UserTarget()
    mothers = (UserComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userComparisonError",
        "event": "failed check user diff",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user diff error",
        "classDescription": "class contained all basic information/functinality of a failed check user diff error"
    }
