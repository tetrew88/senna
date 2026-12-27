"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.failedWriteJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedWriteJsonFile, FailedWriteConfigFile, JsonConfigFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "jsonConfigFileWriteError",
        "event": "failed write json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write json config file error",
        "classDescription": "class contained all basic information/functinality of a failed write json config file error"
    }
