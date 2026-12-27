"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileOperationErrors.bytesLogFileWriteErrors.failedAppendBytesLogFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendBytesLogFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendBytesLogFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendBytesLogFile
    target = BytesLogFileTarget()
    mothers = (FailedAppendBytesFile, FailedAppendLogFile, BytesLogFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "bytesLogFileWriteError",
        "event": "failed append bytes log file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append bytes log file error",
        "classDescription": "class contained all basic information/functinality of a failed append bytes log file error"
    }
