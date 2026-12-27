"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileSerializationEvents.jsonConfigFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonConfigFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonConfigFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonConfigFileSerialized
    target = JsonConfigFileTarget()
    mothers = (JsonFileSerialized, ConfigFileSerialized, JsonConfigFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonConfigFileSerializationEvent",
        "event": "json config file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json config file serialized event",
        "classDescription": "class contained all basic information/functinality of a json config file serialized event"
    }
