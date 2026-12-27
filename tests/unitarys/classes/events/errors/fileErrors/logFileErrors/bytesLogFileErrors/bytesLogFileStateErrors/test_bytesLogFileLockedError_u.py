"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileLockedError
    target = BytesLogFileTarget()
    mothers = (BytesFileLockedError, LogFileLockedError, BytesLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesLogFileStateError",
        "event": "bytes log file locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of bytes log file locked error",
        "classDescription": "class contained all basic information/functinality of a bytes log file locked error"
    }
