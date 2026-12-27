"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedInitializeJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedInitializeJsonFile, FailedInitializeConfigFile, JsonConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleError",
        "event": "failed initialize json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize json config file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize json config file error"
    }
