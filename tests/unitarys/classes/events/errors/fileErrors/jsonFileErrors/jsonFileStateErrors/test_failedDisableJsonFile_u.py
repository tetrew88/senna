"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedDisableJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableJsonFile
    target = JsonFileTarget()
    mothers = (FailedDisableFile, JsonFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonFileStateError",
        "event": "failed disable json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable json file error",
        "classDescription": "class contained all basic information/functinality of a failed disable json file error"
    }
