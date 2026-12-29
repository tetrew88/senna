"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userComparisonErrors.incompatibleUserComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleUserComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleUserComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleUserComparison
    target = UserTarget()
    mothers = (UserComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "userComparisonError",
        "event": "incompatible user comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible user comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible user comparison error"
    }
