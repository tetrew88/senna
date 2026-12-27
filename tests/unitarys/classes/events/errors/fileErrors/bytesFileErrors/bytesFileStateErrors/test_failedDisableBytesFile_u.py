"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedDisableBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableBytesFile
    target = BytesFileTarget()
    mothers = (FailedDisableFile, BytesFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesFileStateError",
        "event": "failed disable bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed disable bytes file error"
    }
