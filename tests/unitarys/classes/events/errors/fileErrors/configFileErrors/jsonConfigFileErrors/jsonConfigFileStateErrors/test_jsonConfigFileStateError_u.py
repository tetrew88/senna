"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.jsonConfigFileStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileStateError
    target = JsonConfigFileTarget()
    mothers = (JsonFileStateError, ConfigFileStateError, JsonConfigFileError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "jsonConfigFileStateError",
        "event": "json config file state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file state error",
        "classDescription": "class contained all basic information/functinality of all json config file state error of the core"
    }
