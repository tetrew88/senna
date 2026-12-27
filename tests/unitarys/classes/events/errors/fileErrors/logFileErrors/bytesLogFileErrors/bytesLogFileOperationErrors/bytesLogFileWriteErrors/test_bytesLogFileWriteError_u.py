"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.bytesLogFileWriteError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileWriteError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileWriteError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileWriteError
    target = BytesLogFileTarget()
    mothers = (BytesFileWriteError, LogFileWriteError, BytesLogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesLogFileWriteError",
        "event": "bytes log file write error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of bytes log file write error",
        "classDescription": "class contained all basic information/functinality of all bytes log file write error of the core"
    }
