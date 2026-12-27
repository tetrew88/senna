"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckLogFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckLogFileWritability
    target = LogFileTarget()
    mothers = (FailedCheckFileWritability, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "logFileInformationError",
        "event": "failed check log file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check log file writability error"
    }
