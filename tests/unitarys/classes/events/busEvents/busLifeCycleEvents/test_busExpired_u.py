"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_busExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusExpired
    target = BusTarget()
    mothers = (BusLifeCycleEvent,)
    defaultValues = {
        "eventType": "busLifeCycleEvent",
        "event": "bus expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus expired event",
        "classDescription": "class contained all basic information/functinality of a bus expired event"
    }
