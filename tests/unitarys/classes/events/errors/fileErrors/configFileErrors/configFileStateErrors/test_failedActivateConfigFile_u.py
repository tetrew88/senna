"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedActivateConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateConfigFile
    target = ConfigFileTarget()
    mothers = (FailedActivateFile, ConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "configFileStateError",
        "event": "failed activate config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate config file error",
        "classDescription": "class contained all basic information/functinality of a failed activate config file error"
    }
