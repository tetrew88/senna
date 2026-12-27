"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventLifeCycleEvent
    target = EventTarget()
    mothers = (ClassLifeCycleEvent, EventEvent)
    defaultValues = {
        "eventType": "eventLifeCycleEvent",
        "event": "event life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event life cycle event",
        "classDescription": "class contained all basic information/functinality of an event life cycle event"
    }
