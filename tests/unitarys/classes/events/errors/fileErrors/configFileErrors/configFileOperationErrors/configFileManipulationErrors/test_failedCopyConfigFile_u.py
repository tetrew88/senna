"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedCopyConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyConfigFile
    target = ConfigFileTarget()
    mothers = (FailedCopyFile, ConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "configFileManipulationError",
        "event": "failed copy config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy config file error",
        "classDescription": "class contained all basic information/functinality of a failed copy config file error"
    }
