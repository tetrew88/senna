"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedDisableBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedDisableBytesFile, FailedDisableLogFile, BytesLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesLogFileStateError",
        "event": "failed disable bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed disable bytes log file error"
    }
