"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileNotFound
    target = LogFileTarget()
    mothers = (FileNotFound, LogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "logFileOperationError",
        "event": "log file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of log file not found error",
        "classDescription": "class contained all basic information/functinality of a log file not found error"
    }
