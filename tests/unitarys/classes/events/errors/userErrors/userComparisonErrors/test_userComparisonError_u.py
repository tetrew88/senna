"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.userComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_userComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the UserComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = UserComparisonError
    target = UserTarget()
    mothers = (ClassComparisonError, UserError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userComparisonError",
        "event": "user comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user comparison error",
        "classDescription": "class contained all basic information/functinality of all user comparison error of the core"
    }
