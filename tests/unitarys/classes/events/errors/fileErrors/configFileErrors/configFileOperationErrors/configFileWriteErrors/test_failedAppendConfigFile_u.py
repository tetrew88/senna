"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.failedAppendConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendConfigFile
    target = ConfigFileTarget()
    mothers = (FailedAppendFile, ConfigFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "configFileWriteError",
        "event": "failed append config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append config file error",
        "classDescription": "class contained all basic information/functinality of a failed append config file error"
    }
