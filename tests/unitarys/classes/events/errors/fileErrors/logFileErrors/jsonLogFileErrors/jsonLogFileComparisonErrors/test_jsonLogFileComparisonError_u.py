"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileComparisonErrors.jsonLogFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_jsonLogFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = JsonLogFileComparisonError
    target = JsonLogFileTarget()
    mothers = (JsonFileComparisonError, LogFileComparisonError, JsonLogFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "jsonLogFileComparisonError",
        "event": "json log file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of json log file comparison error",
        "classDescription": "class contained all basic information/functinality of all json log file comparison error of the core"
    }
