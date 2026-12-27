"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedUpdateBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateBytesFile, FailedUpdateConfigFile, BytesConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleError",
        "event": "failed update bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file error"
    }
