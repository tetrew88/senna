"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileOperationErrors.configFileAlreadyExists import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileAlreadyExists_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileAlreadyExists

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileAlreadyExists
    target = ConfigFileTarget()
    mothers = (FileAlreadyExists, ConfigFileOperationError)
    defaultValues = {
        "fileAction": "",
        "eventType": "configFileOperationError",
        "event": "config file already exists",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of config file already exists error",
        "classDescription": "class contained all basic information/functinality of a config file already exists error"
    }
