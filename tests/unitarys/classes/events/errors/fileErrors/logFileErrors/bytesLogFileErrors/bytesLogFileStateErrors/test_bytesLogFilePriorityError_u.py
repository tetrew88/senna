"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFilePriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFilePriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFilePriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFilePriorityError
    target = BytesLogFileTarget()
    mothers = (BytesFilePriorityError, LogFilePriorityError, BytesLogFileStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "bytesLogFileStateError",
        "event": "bytes log file priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bytes log file priority error",
        "classDescription": "class contained all basic information/functinality of a bytes log file priority error"
    }
