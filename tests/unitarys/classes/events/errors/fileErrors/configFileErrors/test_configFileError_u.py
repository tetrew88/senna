"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileError import *
from tests.commons.commonTargetEventTests_u import *

class Test_configFileError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ConfigFileError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ConfigFileError
    target = ConfigFileTarget()
    mothers = (ConfigFileEvent, FileError)
    defaultValues = {
        "eventType": "configFileError",
        "event": "config file error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of config file error",
        "classDescription": "class contained all basic information/functinality of all config file error of the core"
    }
