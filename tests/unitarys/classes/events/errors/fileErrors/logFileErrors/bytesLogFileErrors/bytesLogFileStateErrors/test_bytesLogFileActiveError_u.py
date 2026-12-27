"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileActiveError
    target = BytesLogFileTarget()
    mothers = (BytesFileActiveError, LogFileActiveError, BytesLogFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesLogFileStateError",
        "event": "bytes log file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of bytes log file active error",
        "classDescription": "class contained all basic information/functinality of a bytes log file active error"
    }
