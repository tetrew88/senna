"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileAccessError
    target = LogFileTarget()
    mothers = (FileAccessError, LogFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "logFileAccessError",
        "event": "log file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of log file access error",
        "classDescription": "class contained all basic information/functinality of all log file access error of the core"
    }
