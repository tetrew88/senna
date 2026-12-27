"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileInactiveError
    target = JsonConfigFileTarget()
    mothers = (JsonFileInactiveError, ConfigFileInactiveError, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonConfigFileStateError",
        "event": "json config file inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json config file inactive error",
        "classDescription": "class contained all basic information/functinality of a json config file inactive error"
    }
