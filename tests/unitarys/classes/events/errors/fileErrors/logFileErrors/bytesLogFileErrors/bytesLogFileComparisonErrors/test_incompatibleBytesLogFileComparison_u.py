"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.incompatibleBytesLogFileComparison import *
from tests.commons.commonOperationTests_u import *

class Test_incompatibleBytesLogFileComparison_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the IncompatibleBytesLogFileComparison

            heritage:
                CommonComparisonTests_u
    """

    eventClass = IncompatibleBytesLogFileComparison
    target = BytesLogFileTarget()
    mothers = (IncompatibleBytesFileComparison, IncompatibleLogFileComparison, BytesLogFileComparisonError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesLogFileComparisonError",
        "event": "incompatible bytes log file comparison",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of incompatible bytes log file comparison error",
        "classDescription": "class contained all basic information/functinality of a incompatible bytes log file comparison error"
    }
