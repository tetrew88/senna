"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedLockBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedLockBytesFile, FailedLockLogFile, BytesLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesLogFileStateError",
        "event": "failed lock bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed lock bytes log file error"
    }
