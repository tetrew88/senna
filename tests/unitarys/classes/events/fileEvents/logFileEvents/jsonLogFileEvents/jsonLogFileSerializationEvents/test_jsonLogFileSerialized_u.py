"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileSerializationEvents.jsonLogFileSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileSerialized
    target = JsonLogFileTarget()
    mothers = (JsonFileSerialized, LogFileSerialized, JsonLogFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "jsonLogFileSerializationEvent",
        "event": "json log file serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file serialized event",
        "classDescription": "class contained all basic information/functinality of a json log file serialized event"
    }
