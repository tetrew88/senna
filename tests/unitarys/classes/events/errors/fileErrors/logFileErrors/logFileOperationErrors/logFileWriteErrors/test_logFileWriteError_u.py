"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileWriteErrors.logFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileWriteError
    target = LogFileTarget()
    mothers = (FileWriteError, LogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "logFileWriteError",
        "event": "log file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of log file write error",
        "classDescription": "class contained all basic information/functinality of all log file write error of the core"
    }
