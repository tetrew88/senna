"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedUnlockJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedUnlockJsonFile, FailedUnlockConfigFile, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonConfigFileStateError",
        "event": "failed unlock json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock json config file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock json config file error"
    }
