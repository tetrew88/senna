"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventExpired
    target = EventTarget()
    mothers = (EventLifeCycleEvent,)
    defaultValues = {
        "eventType": "eventLifeCycleEvent",
        "event": "event expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event expired event",
        "classDescription": "class contained all basic information/functinality of an event expired event"
    }
