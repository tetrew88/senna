"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedMoveConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveConfigFile
    target = ConfigFileTarget()
    mothers = (FailedMoveFile, ConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "configFileManipulationError",
        "event": "failed move config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move config file error",
        "classDescription": "class contained all basic information/functinality of a failed move config file error"
    }
