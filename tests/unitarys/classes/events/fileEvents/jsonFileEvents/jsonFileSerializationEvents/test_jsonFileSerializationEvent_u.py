"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileSerializationEvent
    target = JsonFileTarget()
    mothers = (FileSerializationEvent, JsonFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonFileSerializationEvent",
        "event": "json file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file serialization event",
        "classDescription": "class contained all basic information/functinality of a json file serialization event"
    }
