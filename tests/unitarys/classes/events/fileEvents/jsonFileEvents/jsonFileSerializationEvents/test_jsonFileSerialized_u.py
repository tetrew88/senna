"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileSerializationEvents.jsonFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonFileSerialized
    target = JsonFileTarget()
    mothers = (FileSerialized, JsonFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonFileSerializationEvent",
        "event": "json file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json file serialized event",
        "classDescription": "class contained all basic information/functinality of a json file serialized event"
    }
