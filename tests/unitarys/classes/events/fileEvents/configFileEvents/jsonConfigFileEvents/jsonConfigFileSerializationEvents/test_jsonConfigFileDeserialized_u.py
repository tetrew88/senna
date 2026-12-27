"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileDeserialized
    target = JsonConfigFileTarget()
    mothers = (JsonFileDeserialized, ConfigFileDeserialized, JsonConfigFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonConfigFileSerializationEvent",
        "event": "json config file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file deserialized event",
        "classDescription": "class contained all basic information/functinality of a json config file deserialized event"
    }
