"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileOperationError
    target = BytesLogFileTarget()
    mothers = (BytesFileOperationError, LogFileOperationError, BytesLogFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesLogFileOperationError",
        "event": "bytes log file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bytes log file operation error",
        "classDescription": "class contained all basic information/functinality of all bytes log file operation error of the core"
    }
