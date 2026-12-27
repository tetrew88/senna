"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.failedAppendLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendLogFile
    target = LogFileTarget()
    mothers = (FailedAppendFile, LogFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "logFileWriteError",
        "event": "failed append log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append log file error",
        "classDescription": "class contained all basic information/functinality of a failed append log file error"
    }
