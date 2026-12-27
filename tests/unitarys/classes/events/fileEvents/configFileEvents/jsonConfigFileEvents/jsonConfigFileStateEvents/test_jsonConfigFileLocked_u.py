"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileLocked
    target = JsonConfigFileTarget()
    mothers = (JsonFileLocked, ConfigFileLocked, JsonConfigFileStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "jsonConfigFileStateEvent",
        "event": "json config file locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file locked event",
        "classDescription": "class contained all basic information/functinality of a json config file locked event"
    }
