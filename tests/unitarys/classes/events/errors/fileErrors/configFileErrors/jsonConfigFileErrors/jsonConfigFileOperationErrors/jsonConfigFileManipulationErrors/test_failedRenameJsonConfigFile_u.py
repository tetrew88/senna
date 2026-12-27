"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedRenameJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedRenameJsonFile, FailedRenameConfigFile, JsonConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "jsonConfigFileManipulationError",
        "event": "failed rename json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename json config file error",
        "classDescription": "class contained all basic information/functinality of a failed rename json config file error"
    }
