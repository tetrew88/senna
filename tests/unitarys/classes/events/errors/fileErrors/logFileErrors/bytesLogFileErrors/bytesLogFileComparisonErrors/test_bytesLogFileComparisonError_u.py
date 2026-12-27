"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileComparisonErrors.bytesLogFileComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_bytesLogFileComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = BytesLogFileComparisonError
    target = BytesLogFileTarget()
    mothers = (BytesFileComparisonError, LogFileComparisonError, BytesLogFileError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "bytesLogFileComparisonError",
        "event": "bytes log file comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes log file comparison error",
        "classDescription": "class contained all basic information/functinality of all bytes log file comparison error of the core"
    }
