"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerSerializationEvents.timerSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerSerialized
    target = TimerTarget()
    mothers = (TimerSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "timerSerializationEvent",
        "event": "timer serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer serialized event",
        "classDescription": "class contained all basic information/functinality of a timer serialized event"
    }
