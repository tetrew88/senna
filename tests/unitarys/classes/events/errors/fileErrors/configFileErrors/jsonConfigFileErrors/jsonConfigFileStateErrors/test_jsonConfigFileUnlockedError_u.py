"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileUnlockedError
    target = JsonConfigFileTarget()
    mothers = (JsonFileUnlockedError, ConfigFileUnlockedError, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonConfigFileStateError",
        "event": "json config file unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json config file unlocked error",
        "classDescription": "class contained all basic information/functinality of a json config file unlocked error"
    }
