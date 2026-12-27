"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedLockJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockJsonFile
    target = JsonFileTarget()
    mothers = (FailedLockFile, JsonFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonFileStateError",
        "event": "failed lock json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock json file error",
        "classDescription": "class contained all basic information/functinality of a failed lock json file error"
    }
