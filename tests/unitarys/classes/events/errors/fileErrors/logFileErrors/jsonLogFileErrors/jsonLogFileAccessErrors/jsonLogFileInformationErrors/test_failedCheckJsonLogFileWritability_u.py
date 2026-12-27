"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.jsonLogFileInformationErrors.failedCheckJsonLogFileWritability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckJsonLogFileWritability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckJsonLogFileWritability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckJsonLogFileWritability
    target = JsonLogFileTarget()
    mothers = (FailedCheckJsonFileWritability, FailedCheckLogFileWritability, JsonLogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonLogFileInformationError",
        "event": "failed check json log file writability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check json log file writability error",
        "classDescription": "class contained all basic information/functinality of a failed check json log file writability error"
    }
