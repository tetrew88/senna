"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.failedCheckUserEquality import *
from tests.commons.commonOperationTests_u import *

class Test_failedCheckUserEquality_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckUserEquality

            heritage:
                CommonComparisonTests_u
    """

    eventClass = FailedCheckUserEquality
    target = UserTarget()
    mothers = (UserComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userComparisonError",
        "event": "failed check user equality",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check user equality error",
        "classDescription": "class contained all basic information/functinality of a failed check user equality error"
    }
