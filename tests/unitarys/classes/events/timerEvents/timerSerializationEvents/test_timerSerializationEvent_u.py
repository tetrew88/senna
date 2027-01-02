"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerSerializationEvents.timerSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerSerializationEvent
    target = TimerTarget()
    mothers = (ClassSerializationEvent, TimerEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "timerSerializationEvent",
        "event": "timer serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer serialization event",
        "classDescription": "class contained all basic information/functinality of a timer serialization event"
    }
