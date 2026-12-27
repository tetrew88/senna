"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.failedWriteLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteLogFile
    target = LogFileTarget()
    mothers = (FailedWriteFile, LogFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "logFileWriteError",
        "event": "failed write log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write log file error",
        "classDescription": "class contained all basic information/functinality of a failed write log file error"
    }
