"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedDisableJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedDisableJsonFile, FailedDisableConfigFile, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonConfigFileStateError",
        "event": "failed disable json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable json config file error",
        "classDescription": "class contained all basic information/functinality of a failed disable json config file error"
    }
