"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.invalidConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidConfigFile
    target = ConfigFileTarget()
    mothers = (ConfigFileAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "configFileAccessError",
        "event": "invalid config file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid config file error",
        "classDescription": "class contained all basic information/functinality of a invalid config file error"
    }
