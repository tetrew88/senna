"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedCopyJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCopyJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCopyJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCopyJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedCopyJsonFile, FailedCopyConfigFile, JsonConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "copy",
        "eventType": "jsonConfigFileManipulationError",
        "event": "failed copy json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed copy json config file error",
        "classDescription": "class contained all basic information/functinality of a failed copy json config file error"
    }
