"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedDisableBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedDisableBytesFile, FailedDisableConfigFile, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesConfigFileStateError",
        "event": "failed disable bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed disable bytes config file error"
    }
