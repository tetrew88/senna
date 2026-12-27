"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileSerializationEvent
    target = JsonLogFileTarget()
    mothers = (JsonFileSerializationEvent, LogFileSerializationEvent, JsonLogFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonLogFileSerializationEvent",
        "event": "json log file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file serialization event",
        "classDescription": "class contained all basic information/functinality of a json log file serialization event"
    }
