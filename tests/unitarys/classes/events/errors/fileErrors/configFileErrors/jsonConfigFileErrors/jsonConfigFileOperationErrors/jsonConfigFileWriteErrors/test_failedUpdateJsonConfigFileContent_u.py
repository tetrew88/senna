"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileWriteErrors.failedUpdateJsonConfigFileContent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFileContent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFileContent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFileContent
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateJsonFileContent, FailedUpdateConfigFileContent, JsonConfigFileWriteError)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "jsonConfigFileWriteError",
        "event": "failed update json config file content",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file content error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file content error"
    }
