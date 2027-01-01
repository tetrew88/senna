"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_busEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusEvent
    target = BusTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "busEvent",
        "event": "bus event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus event",
        "classDescription": "class contained all basic information/functinality of all bus event of the core"
    }
