"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileAccessError
    target = JsonConfigFileTarget()
    mothers = (JsonFileAccessError, ConfigFileAccessError, JsonConfigFileError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonConfigFileAccessError",
        "event": "json config file access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of json config file access error",
        "classDescription": "class contained all basic information/functinality of all json config file access error of the core"
    }
