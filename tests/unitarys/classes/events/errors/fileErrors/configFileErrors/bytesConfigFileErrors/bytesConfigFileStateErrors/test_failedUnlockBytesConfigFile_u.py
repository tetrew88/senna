"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedUnlockBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedUnlockBytesFile, FailedUnlockConfigFile, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "bytesConfigFileStateError",
        "event": "failed unlock bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed unlock bytes config file error"
    }
