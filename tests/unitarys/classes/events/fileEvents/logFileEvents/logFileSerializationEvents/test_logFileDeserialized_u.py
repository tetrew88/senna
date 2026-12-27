"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileDeserialized
    target = LogFileTarget()
    mothers = (FileDeserialized, LogFileSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "logFileSerializationEvent",
        "event": "log file deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file deserialized event",
        "classDescription": "class contained all basic information/functinality of a log file deserialized event"
    }
