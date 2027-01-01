"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_busLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusLifeCycleEvent
    target = BusTarget()
    mothers = (ClassLifeCycleEvent, BusEvent)
    defaultValues = {
        "eventType": "busLifeCycleEvent",
        "event": "bus life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus life cycle event",
        "classDescription": "class contained all basic information/functinality of a bus life cycle event"
    }
