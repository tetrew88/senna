"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.invalidJsonConfigFile import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidJsonConfigFile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidJsonConfigFile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidJsonConfigFile
    target = JsonConfigFileTarget()
    mothers = (InvalidJsonFile, InvalidConfigFile, JsonConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "check",
        "eventType": "jsonConfigFileAccessError",
        "event": "invalid json config file",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of invalid json config file error",
        "classDescription": "class contained all basic information/functinality of a invalid json config file error"
    }
