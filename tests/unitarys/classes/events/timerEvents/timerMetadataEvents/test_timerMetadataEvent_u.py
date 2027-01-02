"""extra import"""
import unittest

"""core imports"""
from classes.events.timerEvents.timerMetadataEvents.timerMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_timerMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the TimerMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = TimerMetadataEvent
    target = TimerTarget()
    mothers = (ClassMetadataEvent, TimerEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "timerMetadataEvent",
        "event": "timer metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of timer metadata event",
        "classDescription": "class contained all basic information/functinality of a timer metadata event"
    }
