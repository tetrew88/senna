"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileLifeCycleErrors.failedUpdateConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateConfigFile
    target = ConfigFileTarget()
    mothers = (FailedUpdateFile, ConfigFileLifeCycleError)
    defaultValues = {
        "eventType": "configFileLifeCycleError",
        "event": "failed update config file",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update config file error",
        "classDescription": "class contained all basic information/functinality of a failed update config file error"
    }
