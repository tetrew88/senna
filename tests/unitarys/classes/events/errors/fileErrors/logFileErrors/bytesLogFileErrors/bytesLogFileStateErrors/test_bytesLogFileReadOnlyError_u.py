"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileStateErrors.bytesLogFileReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileReadOnlyError
    target = BytesLogFileTarget()
    mothers = (BytesFileReadOnlyError, LogFileReadOnlyError, BytesLogFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesLogFileStateError",
        "event": "bytes log file read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of bytes log file read only error",
        "classDescription": "class contained all basic information/functinality of a bytes log file read only error"
    }
