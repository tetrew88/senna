"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventEvent
    target = EventTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "eventEvent",
        "event": "event event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event event",
        "classDescription": "class contained all basic information/functinality of all event event of the core"
    }
