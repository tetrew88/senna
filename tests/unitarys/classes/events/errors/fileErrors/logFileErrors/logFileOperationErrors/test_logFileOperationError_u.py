"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileOperationError
    target = LogFileTarget()
    mothers = (FileOperationError, LogFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "logFileOperationError",
        "event": "log file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file operation error",
        "classDescription": "class contained all basic information/functinality of all log file operation error of the core"
    }
