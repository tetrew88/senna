"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.incompatibleJsonLogFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleJsonLogFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleJsonLogFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleJsonLogFileComparison
    target = JsonLogFileTarget()
    mothers = (IncompatibleJsonFileComparison, IncompatibleLogFileComparison, JsonLogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonLogFileComparisonError",
        "event": "incompatible json log file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible json log file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible json log file comparison error"
    }
