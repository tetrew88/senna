"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedRenameConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRenameConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRenameConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRenameConfigFile
    target = ConfigFileTarget()
    mothers = (FailedRenameFile, ConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "rename",
        "eventType": "configFileManipulationError",
        "event": "failed rename config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed rename config file error",
        "classDescription": "class contained all basic information/functinality of a failed rename config file error"
    }
