"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedUnlockBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockBytesFile
    target = BytesFileTarget()
    mothers = (FailedUnlockFile, BytesFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesFileStateError",
        "event": "failed unlock bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock bytes file error"
    }
