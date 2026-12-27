"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.failedWriteBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteBytesFile
    target = BytesFileTarget()
    mothers = (FailedWriteFile, BytesFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "bytesFileWriteError",
        "event": "failed write bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed write bytes file error"
    }
