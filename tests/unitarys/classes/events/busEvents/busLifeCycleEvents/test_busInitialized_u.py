"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_busInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusInitialized
    target = BusTarget()
    mothers = (BusLifeCycleEvent,)
    defaultValues = {
        "eventType": "busLifeCycleEvent",
        "event": "bus initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus initialized event",
        "classDescription": "class contained all basic information/functinality of a bus initialized event"
    }
