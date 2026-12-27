"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileModificationDenied
    target = JsonConfigFileTarget()
    mothers = (JsonFileModificationDenied, ConfigFileModificationDenied, JsonConfigFileStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "jsonConfigFileStateEvent",
        "event": "json config file modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of json config file modification denied event",
        "classDescription": "class contained all basic information/functinality of a json config file modification denied event"
    }
