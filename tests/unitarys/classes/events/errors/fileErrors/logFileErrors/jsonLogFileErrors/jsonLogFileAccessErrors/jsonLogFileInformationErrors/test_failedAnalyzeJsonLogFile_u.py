"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedAnalyzeJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAnalyzeJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAnalyzeJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAnalyzeJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedAnalyzeLogFile, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "analyze",
        "eventType": "jsonLogFileInformationError",
        "event": "failed analyze json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed analyze json log file error",
        "classDescription": "class contained all basic information/functinality of a failed analyze json log file error"
    }
