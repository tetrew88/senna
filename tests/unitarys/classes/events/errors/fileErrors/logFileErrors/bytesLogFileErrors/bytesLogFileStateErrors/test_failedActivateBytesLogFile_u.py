"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.failedActivateBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedActivateBytesFile, FailedActivateLogFile, BytesLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesLogFileStateError",
        "event": "failed activate bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed activate bytes log file error"
    }
