"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_busStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusStateEvent
    target = BusTarget()
    mothers = (ClassStateEvent, BusEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "busStateEvent",
        "event": "bus state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus state event",
        "classDescription": "class contained all basic information/functinality of a bus state event"
    }
