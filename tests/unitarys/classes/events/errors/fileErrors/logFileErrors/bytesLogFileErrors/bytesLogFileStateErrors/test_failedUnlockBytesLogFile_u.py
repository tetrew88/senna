"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedUnlockBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedUnlockBytesFile, FailedUnlockLogFile, BytesLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesLogFileStateError",
        "event": "failed unlock bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock bytes log file error"
    }
