"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileAccessDenied
    target = LogFileTarget()
    mothers = (FileAccessDenied, LogFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "logFileAccessError",
        "event": "log file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of log file access denied error",
        "classDescription": "class contained all basic information/functinality of a log file access denied error"
    }
