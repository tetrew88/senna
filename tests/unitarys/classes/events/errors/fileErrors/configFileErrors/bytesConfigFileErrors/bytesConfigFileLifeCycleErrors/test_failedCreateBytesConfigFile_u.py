"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileLifeCycleErrors.failedCreateBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedCreateBytesFile, FailedCreateConfigFile, BytesConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "bytesConfigFileLifeCycleError",
        "event": "failed create bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed create bytes config file error"
    }
