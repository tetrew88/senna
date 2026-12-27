"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventAccessEvent
    target = EventTarget()
    mothers = (ClassAccessEvent, EventEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "eventAccessEvent",
        "event": "event access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event access event",
        "classDescription": "class contained all basic information/functinality of an event access event"
    }
