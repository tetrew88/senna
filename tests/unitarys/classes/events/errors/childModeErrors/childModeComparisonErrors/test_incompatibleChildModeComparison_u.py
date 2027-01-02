"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.incompatibleChildModeComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleChildModeComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleChildModeComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleChildModeComparison
    target = ChildModeTarget()
    mothers = (ChildModeComparisonError,)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "childModeComparisonError",
        "event": "incompatible child mode comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible child mode comparison error",
        "classDescription": "class contained all basic information/functinality of an incompatible child mode comparison error"
    }
