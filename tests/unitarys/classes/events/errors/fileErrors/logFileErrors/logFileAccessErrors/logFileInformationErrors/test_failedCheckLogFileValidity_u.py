"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileValidity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckLogFileValidity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileValidity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckLogFileValidity
    target = LogFileTarget()
    mothers = (LogFileInformationError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "logFileInformationError",
        "event": "failed check log file validity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file validity error",
        "classDescription": "class contained all basic information/functinality of a failed check log file validity error"
    }
