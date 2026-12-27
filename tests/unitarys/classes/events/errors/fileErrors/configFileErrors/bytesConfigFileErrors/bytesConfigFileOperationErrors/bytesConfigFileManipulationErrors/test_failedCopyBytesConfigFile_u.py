"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.failedCopyBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedCopyBytesFile, FailedCopyConfigFile, BytesConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "bytesConfigFileManipulationError",
        "event": "failed copy bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed copy bytes config file error"
    }
