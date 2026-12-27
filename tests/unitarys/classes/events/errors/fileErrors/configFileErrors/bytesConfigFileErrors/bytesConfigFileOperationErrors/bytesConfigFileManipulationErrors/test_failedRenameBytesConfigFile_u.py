"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.failedRenameBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedRenameBytesFile, FailedRenameConfigFile, BytesConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "bytesConfigFileManipulationError",
        "event": "failed rename bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed rename bytes config file error"
    }
