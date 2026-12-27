"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedLockBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockBytesFile
    target = BytesFileTarget()
    mothers = (FailedLockFile, BytesFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesFileStateError",
        "event": "failed lock bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed lock bytes file error"
    }
