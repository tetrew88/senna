"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileActiveError
    target = JsonConfigFileTarget()
    mothers = (JsonFileActiveError, ConfigFileActiveError, JsonConfigFileStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "jsonConfigFileStateError",
        "event": "json config file active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of json config file active error",
        "classDescription": "class contained all basic information/functinality of a json config file active error"
    }
