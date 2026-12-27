"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedUnlockJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockJsonFile
    target = JsonFileTarget()
    mothers = (FailedUnlockFile, JsonFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonFileStateError",
        "event": "failed unlock json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock json file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock json file error"
    }
