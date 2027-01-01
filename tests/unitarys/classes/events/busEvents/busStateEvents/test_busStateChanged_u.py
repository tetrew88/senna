"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_busStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusStateChanged
    target = BusTarget()
    mothers = (BusStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "busStateEvent",
        "event": "bus state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus state changed event",
        "classDescription": "class contained all basic information/functinality of a bus state changed event"
    }
