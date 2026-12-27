"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventDeleted import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventDeleted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventDeleted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventDeleted
    target = EventTarget()
    mothers = (EventLifeCycleEvent,)
    defaultValues = {
        "eventType": "eventLifeCycleEvent",
        "event": "event deleted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event deleted event",
        "classDescription": "class contained all basic information/functinality of an event deleted event"
    }
