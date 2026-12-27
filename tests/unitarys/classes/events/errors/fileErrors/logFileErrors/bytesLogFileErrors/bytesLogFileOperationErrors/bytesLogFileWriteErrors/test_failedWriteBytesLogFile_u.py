"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.failedWriteBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedWriteBytesFile, FailedWriteLogFile, BytesLogFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "bytesLogFileWriteError",
        "event": "failed write bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed write bytes log file error"
    }
