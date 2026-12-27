"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileAccessDenied
    target = JsonConfigFileTarget()
    mothers = (JsonFileAccessDenied, ConfigFileAccessDenied, JsonConfigFileAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "jsonConfigFileAccessError",
        "event": "json config file access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of json config file access denied error",
        "classDescription": "class contained all basic information/functinality of a json config file access denied error"
    }
