"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileReadability import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckLogFileReadability_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileReadability

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckLogFileReadability
    target = LogFileTarget()
    mothers = (FailedCheckFileReadability, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "logFileInformationError",
        "event": "failed check log file readability",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file readability error",
        "classDescription": "class contained all basic information/functinality of a failed check log file readability error"
    }
