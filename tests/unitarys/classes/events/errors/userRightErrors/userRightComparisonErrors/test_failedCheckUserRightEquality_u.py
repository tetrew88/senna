"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.failedCheckUserRightEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckUserRightEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserRightEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckUserRightEquality
    target = UserRightTarget()
    mothers = (UserRightComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userRightComparisonError",
        "event": "failed check user right equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user right equality error",
        "classDescription": "class contained all basic information/functinality of a failed check user right equality error"
    }
