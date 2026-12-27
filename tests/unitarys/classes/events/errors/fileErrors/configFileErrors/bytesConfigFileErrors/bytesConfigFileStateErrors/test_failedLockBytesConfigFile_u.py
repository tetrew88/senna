"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileStateErrors.failedLockBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedLockBytesFile, FailedLockConfigFile, BytesConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "bytesConfigFileStateError",
        "event": "failed lock bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed lock bytes config file error"
    }
