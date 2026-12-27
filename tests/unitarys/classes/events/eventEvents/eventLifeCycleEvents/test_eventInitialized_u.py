"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventInitialized
    target = EventTarget()
    mothers = (EventLifeCycleEvent,)
    defaultValues = {
        "eventType": "eventLifeCycleEvent",
        "event": "event initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event initialized event",
        "classDescription": "class contained all basic information/functinality of an event initialized event"
    }
