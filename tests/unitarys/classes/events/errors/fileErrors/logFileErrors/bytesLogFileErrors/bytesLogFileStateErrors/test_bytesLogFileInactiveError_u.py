"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileInactiveError
    target = BytesLogFileTarget()
    mothers = (BytesFileInactiveError, LogFileInactiveError, BytesLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesLogFileStateError",
        "event": "bytes log file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes log file inactive error",
        "classDescription": "class contained all basic information/functinality of a bytes log file inactive error"
    }
