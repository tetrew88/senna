"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileNotFound
    target = ConfigFileTarget()
    mothers = (FileNotFound, ConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "configFileOperationError",
        "event": "config file not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of config file not found error",
        "classDescription": "class contained all basic information/functinality of a config file not found error"
    }
