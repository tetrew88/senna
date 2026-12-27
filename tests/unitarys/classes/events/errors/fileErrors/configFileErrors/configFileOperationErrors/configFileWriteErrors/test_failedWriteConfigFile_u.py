"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.failedWriteConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteConfigFile
    target = ConfigFileTarget()
    mothers = (FailedWriteFile, ConfigFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "configFileWriteError",
        "event": "failed write config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write config file error",
        "classDescription": "class contained all basic information/functinality of a failed write config file error"
    }
