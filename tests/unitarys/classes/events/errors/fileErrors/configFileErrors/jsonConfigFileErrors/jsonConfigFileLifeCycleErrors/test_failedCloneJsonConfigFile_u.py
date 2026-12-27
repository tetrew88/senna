"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedCloneJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedCloneJsonFile, FailedCloneConfigFile, JsonConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleError",
        "event": "failed clone json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone json config file error",
        "classDescription": "class contained all basic information/functinality of a failed clone json config file error"
    }
