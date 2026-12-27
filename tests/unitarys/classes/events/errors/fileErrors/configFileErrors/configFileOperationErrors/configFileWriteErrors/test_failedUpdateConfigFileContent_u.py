"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileWriteErrors.failedUpdateConfigFileContent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFileContent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFileContent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFileContent
    target = ConfigFileTarget()
    mothers = (ConfigFileWriteError,)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "configFileWriteError",
        "event": "failed update config file content",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file content error",
        "classDescription": "class contained all basic information/functinality of a failed update config file content error"
    }
