"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.incompatibleLogFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleLogFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleLogFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleLogFileComparison
    target = LogFileTarget()
    mothers = (IncompatibleFileComparison, LogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "logFileComparisonError",
        "event": "incompatible log file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible log file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible log file comparison error"
    }
