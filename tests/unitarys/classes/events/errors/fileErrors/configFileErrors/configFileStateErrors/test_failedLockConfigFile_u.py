"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedLockConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockConfigFile
    target = ConfigFileTarget()
    mothers = (FailedLockFile, ConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "configFileStateError",
        "event": "failed lock config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock config file error",
        "classDescription": "class contained all basic information/functinality of a failed lock config file error"
    }
