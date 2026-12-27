"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedAnalyzeLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAnalyzeLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAnalyzeLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAnalyzeLogFile
    target = LogFileTarget()
    mothers = (LogFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "logFileInformationError",
        "event": "failed analyze log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed analyze log file error",
        "classDescription": "class contained all basic information/functinality of a failed analyze log file error"
    }
