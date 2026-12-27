"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileAccessErrors.bytesLogFileInformationErrors.failedAnalyzeBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAnalyzeBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAnalyzeBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAnalyzeBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedAnalyzeBytesFile, FailedAnalyzeLogFile, BytesLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "bytesLogFileInformationError",
        "event": "failed analyze bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed analyze bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed analyze bytes log file error"
    }
