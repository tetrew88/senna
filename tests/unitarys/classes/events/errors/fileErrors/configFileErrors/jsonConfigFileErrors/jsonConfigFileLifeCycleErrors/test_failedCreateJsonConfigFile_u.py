"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedCreateJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (FailedCreateJsonFile, FailedCreateConfigFile, JsonConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "jsonConfigFileLifeCycleError",
        "event": "failed create json config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create json config file error",
        "classDescription": "class contained all basic information/functinality of a failed create json config file error"
    }
