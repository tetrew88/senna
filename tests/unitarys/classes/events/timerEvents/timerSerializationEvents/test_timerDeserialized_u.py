"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerSerializationEvents.timerDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerDeserialized
    target = TimerTarget()
    mothers = (TimerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "timerSerializationEvent",
        "event": "timer deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer deserialized event",
        "classDescription": "class contained all basic information/functinality of a timer deserialized event"
    }
