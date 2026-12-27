"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedInitializeBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedInitializeBytesFile, FailedInitializeConfigFile, BytesConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleError",
        "event": "failed initialize bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize bytes config file error"
    }
