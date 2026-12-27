"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileComparisonErrors.logFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_logFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the LogFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = LogFileComparisonError
    target = LogFileTarget()
    mothers = (FileComparisonError, LogFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "logFileComparisonError",
        "event": "log file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of log file comparison error",
        "classDescription": "class contained all basic information/functinality of all log file comparison error of the core"
    }
