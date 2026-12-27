"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventLifeCycleEvents.eventUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventUpdated
    target = EventTarget()
    mothers = (EventLifeCycleEvent,)
    defaultValues = {
        "eventType": "eventLifeCycleEvent",
        "event": "event updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event updated event",
        "classDescription": "class contained all basic information/functinality of an event updated event"
    }
