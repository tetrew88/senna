"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileOperationErrors.jsonConfigFileManipulationErrors.failedDeleteJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedDeleteJsonFile, FailedDeleteConfigFile, JsonConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "jsonConfigFileManipulationError",
        "event": "failed delete json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete json config file error",
        "classDescription": "class contained all basic information/functinality of a failed delete json config file error"
    }
