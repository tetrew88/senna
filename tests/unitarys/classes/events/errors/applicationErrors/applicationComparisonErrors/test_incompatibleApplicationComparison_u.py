"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationComparisonErrors.incompatibleApplicationComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleApplicationComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleApplicationComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleApplicationComparison
    target = ApplicationTarget()
    mothers = (ApplicationComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationComparisonError",
        "event": "incompatible application comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible application comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible application comparison error"
    }
