"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileError
    target = LogFileTarget()
    mothers = (LogFileEvent, FileError)
    defaultValues = {
        "eventType": "logFileError",
        "event": "log file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file error",
        "classDescription": "class contained all basic information/functinality of all log file error of the core"
    }
