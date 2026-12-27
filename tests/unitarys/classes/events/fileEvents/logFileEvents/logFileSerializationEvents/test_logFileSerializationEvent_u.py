"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileSerializationEvents.logFileSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileSerializationEvent
    target = LogFileTarget()
    mothers = (FileSerializationEvent, LogFileEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "logFileSerializationEvent",
        "event": "log file serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file serialization event",
        "classDescription": "class contained all basic information/functinality of a log file serialization event"
    }
