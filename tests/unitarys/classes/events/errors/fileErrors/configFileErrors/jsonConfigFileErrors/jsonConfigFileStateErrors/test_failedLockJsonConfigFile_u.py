"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedLockJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedLockJsonFile, FailedLockConfigFile, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonConfigFileStateError",
        "event": "failed lock json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock json config file error",
        "classDescription": "class contained all basic information/functinality of a failed lock json config file error"
    }
