"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedActivateJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedActivateJsonFile, FailedActivateConfigFile, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonConfigFileStateError",
        "event": "failed activate json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate json config file error",
        "classDescription": "class contained all basic information/functinality of a failed activate json config file error"
    }
