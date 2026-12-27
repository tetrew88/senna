"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileStateError
    target = BytesLogFileTarget()
    mothers = (BytesFileStateError, LogFileStateError, BytesLogFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "bytesLogFileStateError",
        "event": "bytes log file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file state error",
        "classDescription": "class contained all basic information/functinality of all bytes log file state error of the core"
    }
