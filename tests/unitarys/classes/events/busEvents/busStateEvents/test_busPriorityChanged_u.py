"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStateEvents.busPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_busPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusPriorityChanged
    target = BusTarget()
    mothers = (BusStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "busStateEvent",
        "event": "bus priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus priority changed event",
        "classDescription": "class contained all basic information/functinality of a bus priority changed event"
    }
