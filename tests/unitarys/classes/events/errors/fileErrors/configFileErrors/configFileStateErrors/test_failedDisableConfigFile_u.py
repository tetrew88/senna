"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedDisableConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableConfigFile
    target = ConfigFileTarget()
    mothers = (FailedDisableFile, ConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "configFileStateError",
        "event": "failed disable config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable config file error",
        "classDescription": "class contained all basic information/functinality of a failed disable config file error"
    }
