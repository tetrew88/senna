"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileManipulationErrors.failedDeleteConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeleteConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeleteConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeleteConfigFile
    target = ConfigFileTarget()
    mothers = (FailedDeleteFile, ConfigFileManipulationError)
    defaultValues = {
        "destinationPath": "",
        "fileAction": "delete",
        "eventType": "configFileManipulationError",
        "event": "failed delete config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed delete config file error",
        "classDescription": "class contained all basic information/functinality of a failed delete config file error"
    }
