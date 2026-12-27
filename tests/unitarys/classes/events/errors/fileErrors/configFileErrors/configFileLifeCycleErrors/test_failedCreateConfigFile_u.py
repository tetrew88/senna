"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedCreateConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateConfigFile
    target = ConfigFileTarget()
    mothers = (FailedCreateFile, ConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "configFileLifeCycleError",
        "event": "failed create config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create config file error",
        "classDescription": "class contained all basic information/functinality of a failed create config file error"
    }
