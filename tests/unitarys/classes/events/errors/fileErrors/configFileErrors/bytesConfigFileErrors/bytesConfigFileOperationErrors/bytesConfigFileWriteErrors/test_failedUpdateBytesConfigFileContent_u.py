"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.failedUpdateBytesConfigFileContent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateBytesConfigFileContent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateBytesConfigFileContent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateBytesConfigFileContent
    target = BytesConfigFileTarget()
    mothers = (FailedUpdateConfigFileContent, BytesConfigFileWriteError)
    defaultValues = {
        "modifiedKeys": [],
        "fileAction": "update",
        "eventType": "bytesConfigFileWriteError",
        "event": "failed update bytes config file content",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update bytes config file content error",
        "classDescription": "class contained all basic information/functinality of a failed update bytes config file content error"
    }
