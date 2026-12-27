"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileComparisonErrors.incompatibleJsonFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleJsonFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleJsonFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleJsonFileComparison
    target = JsonFileTarget()
    mothers = (IncompatibleFileComparison, JsonFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonFileComparisonError",
        "event": "incompatible json file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible json file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible json file comparison error"
    }
