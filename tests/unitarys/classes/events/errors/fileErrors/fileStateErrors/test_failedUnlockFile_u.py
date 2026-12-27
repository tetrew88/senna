"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedUnlockFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockFile
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "fileStateError",
        "event": "failed unlock file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock file error"
    }
