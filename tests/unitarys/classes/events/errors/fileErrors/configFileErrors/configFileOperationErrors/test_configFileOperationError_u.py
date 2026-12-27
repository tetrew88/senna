"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileOperationError
    target = ConfigFileTarget()
    mothers = (FileOperationError, ConfigFileError)
    defaultValues = {
        "fileAction": "",
        "eventType": "configFileOperationError",
        "event": "config file operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file operation error",
        "classDescription": "class contained all basic information/functinality of all config file operation error of the core"
    }
