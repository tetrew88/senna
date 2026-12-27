"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedCloneConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneConfigFile
    target = ConfigFileTarget()
    mothers = (FailedCloneFile, ConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "configFileLifeCycleError",
        "event": "failed clone config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone config file error",
        "classDescription": "class contained all basic information/functinality of a failed clone config file error"
    }
