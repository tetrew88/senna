"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileInformationErrors.failedCheckLogFileSymlink import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckLogFileSymlink_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckLogFileSymlink

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckLogFileSymlink
    target = LogFileTarget()
    mothers = (FailedCheckFileSymlink, LogFileInformationError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "logFileInformationError",
        "event": "failed check log file symlink",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check log file symlink error",
        "classDescription": "class contained all basic information/functinality of a failed check log file symlink error"
    }
