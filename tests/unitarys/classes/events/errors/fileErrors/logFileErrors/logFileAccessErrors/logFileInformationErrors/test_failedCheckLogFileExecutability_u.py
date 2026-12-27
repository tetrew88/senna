"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileExecutability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckLogFileExecutability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileExecutability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckLogFileExecutability
    target = LogFileTarget()
    mothers = (FailedCheckFileExecutability, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "logFileInformationError",
        "event": "failed check log file executability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file executability error",
        "classDescription": "class contained all basic information/functinality of a failed check log file executability error"
    }
