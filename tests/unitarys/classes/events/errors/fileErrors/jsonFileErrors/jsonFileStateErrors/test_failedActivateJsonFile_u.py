"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedActivateJsonFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateJsonFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateJsonFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateJsonFile
    target = JsonFileTarget()
    mothers = (FailedActivateFile, JsonFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonFileStateError",
        "event": "failed activate json file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate json file error",
        "classDescription": "class contained all basic information/functinality of a failed activate json file error"
    }
