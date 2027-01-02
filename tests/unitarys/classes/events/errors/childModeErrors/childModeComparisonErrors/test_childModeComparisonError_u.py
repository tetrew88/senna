"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeComparisonErrors.childModeComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_childModeComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ChildModeComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ChildModeComparisonError
    target = ChildModeTarget()
    mothers = (ClassComparisonError, ChildModeError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "childModeComparisonError",
        "event": "child mode comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of child mode comparison error",
        "classDescription": "class contained all basic information/functinality of all child mode comparison error of the core"
    }
