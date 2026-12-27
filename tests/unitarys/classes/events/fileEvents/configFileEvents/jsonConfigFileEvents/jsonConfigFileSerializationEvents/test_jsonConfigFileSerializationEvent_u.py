"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileSerializationEvent
    target = JsonConfigFileTarget()
    mothers = (JsonFileSerializationEvent, ConfigFileSerializationEvent, JsonConfigFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonConfigFileSerializationEvent",
        "event": "json config file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file serialization event",
        "classDescription": "class contained all basic information/functinality of a json config file serialization event"
    }
