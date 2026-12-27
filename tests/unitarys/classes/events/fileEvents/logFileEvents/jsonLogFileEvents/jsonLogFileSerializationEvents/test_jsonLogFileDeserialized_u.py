"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileDeserialized
    target = JsonLogFileTarget()
    mothers = (JsonFileDeserialized, LogFileDeserialized, JsonLogFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonLogFileSerializationEvent",
        "event": "json log file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file deserialized event",
        "classDescription": "class contained all basic information/functinality of a json log file deserialized event"
    }
