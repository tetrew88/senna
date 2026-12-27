"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileOperationErrors.bytesFileWriteErrors.failedAppendBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendBytesFile
    target = BytesFileTarget()
    mothers = (FailedAppendFile, BytesFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "bytesFileWriteError",
        "event": "failed append bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed append bytes file error"
    }
