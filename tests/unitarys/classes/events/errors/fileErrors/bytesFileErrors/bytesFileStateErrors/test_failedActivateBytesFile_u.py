"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.bytesFileErrors.bytesFileStateErrors.failedActivateBytesFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateBytesFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateBytesFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateBytesFile
    target = BytesFileTarget()
    mothers = (FailedActivateFile, BytesFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesFileStateError",
        "event": "failed activate bytes file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate bytes file error",
        "classDescription": "class contained all basic information/functinality of a failed activate bytes file error"
    }
