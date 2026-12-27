"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_bytesLogFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BytesLogFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BytesLogFileNotFound
    target = BytesLogFileTarget()
    mothers = (BytesFileNotFound, LogFileNotFound, BytesLogFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "bytesLogFileOperationError",
        "event": "bytes log file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of bytes log file not found error",
        "classDescription": "class contained all basic information/functinality of a bytes log file not found error"
    }
