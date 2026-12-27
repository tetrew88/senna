"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileUnlockedError
    target = BytesLogFileTarget()
    mothers = (BytesFileUnlockedError, LogFileUnlockedError, BytesLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesLogFileStateError",
        "event": "bytes log file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes log file unlocked error",
        "classDescription": "class contained all basic information/functinality of a bytes log file unlocked error"
    }
