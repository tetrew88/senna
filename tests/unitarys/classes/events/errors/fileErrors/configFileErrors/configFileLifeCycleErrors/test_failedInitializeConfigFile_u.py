"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedInitializeConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeConfigFile
    target = ConfigFileTarget()
    mothers = (FailedInitializeFile, ConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "configFileLifeCycleError",
        "event": "failed initialize config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize config file error",
        "classDescription": "class contained all basic information/functinality of a failed initialize config file error"
    }
