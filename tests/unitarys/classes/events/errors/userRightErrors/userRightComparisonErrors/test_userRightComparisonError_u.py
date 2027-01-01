"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.userRightComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_userRightComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the UserRightComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = UserRightComparisonError
    target = UserRightTarget()
    mothers = (ClassComparisonError, UserRightError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userRightComparisonError",
        "event": "user right comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user right comparison error",
        "classDescription": "class contained all basic information/functinality of all user right comparison error of the core"
    }
