"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.failedAppendBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAppendBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAppendBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAppendBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedAppendBytesFile, FailedAppendConfigFile, BytesConfigFileWriteError)
    defaultValues = {
        "fileAction": "append",
        "eventType": "bytesConfigFileWriteError",
        "event": "failed append bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed append bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed append bytes config file error"
    }
