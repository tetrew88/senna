"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedLockFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockFile
    target = FileTarget()
    mothers = (FileStateError,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "fileStateError",
        "event": "failed lock file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock file error",
        "classDescription": "class contained all basic information/functinality of a failed lock file error"
    }
