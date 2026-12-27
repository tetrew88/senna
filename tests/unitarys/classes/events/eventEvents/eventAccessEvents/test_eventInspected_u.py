"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventAccessEvents.eventInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventInspected
    target = EventTarget()
    mothers = (EventAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "eventAccessEvent",
        "event": "event inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of event inspected event",
        "classDescription": "class contained all basic information/functinality of an event inspected event"
    }
