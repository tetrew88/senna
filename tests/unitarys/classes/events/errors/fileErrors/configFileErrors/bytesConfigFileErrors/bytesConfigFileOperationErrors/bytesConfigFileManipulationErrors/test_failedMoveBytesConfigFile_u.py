"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.bytesConfigFileErrors.bytesConfigFileOperationErrors.bytesConfigFileManipulationErrors.failedMoveBytesConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveBytesConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveBytesConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveBytesConfigFile
    target = BytesConfigFileTarget()
    mothers = (FailedMoveBytesFile, FailedMoveConfigFile, BytesConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "bytesConfigFileManipulationError",
        "event": "failed move bytes config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move bytes config file error",
        "classDescription": "class contained all basic information/functinality of a failed move bytes config file error"
    }
