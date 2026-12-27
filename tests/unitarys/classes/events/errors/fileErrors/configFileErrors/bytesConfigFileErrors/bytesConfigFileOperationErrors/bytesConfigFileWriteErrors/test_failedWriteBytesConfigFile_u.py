"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileWriteErrors.failedWriteBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedWriteBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedWriteBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedWriteBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedWriteBytesFile, FailedWriteConfigFile, BytesConfigFileWriteError)
    defaultValues = {
        "fileAction": "write",
        "eventType": "bytesConfigFileWriteError",
        "event": "failed write bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed write bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed write bytes config file error"
    }
