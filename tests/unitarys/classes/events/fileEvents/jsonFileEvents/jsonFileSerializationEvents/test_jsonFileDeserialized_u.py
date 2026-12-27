"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileDeserialized
    target = JsonFileTarget()
    mothers = (FileDeserialized, JsonFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonFileSerializationEvent",
        "event": "json file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file deserialized event",
        "classDescription": "class contained all basic information/functinality of a json file deserialized event"
    }
