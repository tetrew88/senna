"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedMoveJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedMoveJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedMoveJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedMoveJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedMoveJsonFile, FailedMoveConfigFile, JsonConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "move",
        "eventType": "jsonConfigFileManipulationError",
        "event": "failed move json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed move json config file error",
        "classDescription": "class contained all basic information/functinality of a failed move json config file error"
    }
