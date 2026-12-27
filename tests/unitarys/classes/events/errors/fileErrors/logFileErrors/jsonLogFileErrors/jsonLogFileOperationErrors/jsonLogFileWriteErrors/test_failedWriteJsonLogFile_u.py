"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileOperationErrors.jsonLogFileWriteErrors.failedWriteJsonLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteJsonLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteJsonLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteJsonLogFile
    target = JsonLogFileTarget()
    mothers = (FailedWriteJsonFile, FailedWriteLogFile, JsonLogFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "jsonLogFileWriteError",
        "event": "failed write json log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write json log file error",
        "classDescription": "class contained all basic information/functinality of a failed write json log file error"
    }
