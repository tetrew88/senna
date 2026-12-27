"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedActivateBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedActivateBytesFile, FailedActivateConfigFile, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesConfigFileStateError",
        "event": "failed activate bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed activate bytes config file error"
    }
