"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileExistence import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckLogFileExistence_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileExistence

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckLogFileExistence
    target = LogFileTarget()
    mothers = (FailedCheckFileExistence, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "logFileInformationError",
        "event": "failed check log file existence",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file existence error",
        "classDescription": "class contained all basic information/functinality of a failed check log file existence error"
    }
