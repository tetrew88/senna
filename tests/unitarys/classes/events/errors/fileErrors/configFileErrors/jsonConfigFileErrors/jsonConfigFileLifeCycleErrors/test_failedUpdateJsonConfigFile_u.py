"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedUpdateJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedUpdateJsonFile, FailedUpdateConfigFile, JsonConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleError",
        "event": "failed update json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update json config file error",
        "classDescription": "class contained all basic information/functinality of a failed update json config file error"
    }
