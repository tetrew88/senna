"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.failedDeleteBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedDeleteBytesFile, FailedDeleteConfigFile, BytesConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "bytesConfigFileManipulationError",
        "event": "failed delete bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed delete bytes config file error"
    }
