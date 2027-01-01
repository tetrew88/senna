"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightComparisonErrors.incompatibleUserRightComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleUserRightComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleUserRightComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleUserRightComparison
    target = UserRightTarget()
    mothers = (UserRightComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userRightComparisonError",
        "event": "incompatible user right comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible user right comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible user right comparison error"
    }
