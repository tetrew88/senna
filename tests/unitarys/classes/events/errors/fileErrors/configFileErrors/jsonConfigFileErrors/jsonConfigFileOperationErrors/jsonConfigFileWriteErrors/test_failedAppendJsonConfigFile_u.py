"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.failedAppendJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedAppendJsonFile, FailedAppendConfigFile, JsonConfigFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "jsonConfigFileWriteError",
        "event": "failed append json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append json config file error",
        "classDescription": "class contained all basic information/functinality of a failed append json config file error"
    }
