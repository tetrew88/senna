"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventCreated
    target = EventTarget()
    mothers = (EventLifeCycleEvent,)
    defaultValues = {
        "eventType": "eventLifeCycleEvent",
        "event": "event created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event created event",
        "classDescription": "class contained all basic information/functinality of an event created event"
    }
