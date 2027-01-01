"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_busCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusCreated
    target = BusTarget()
    mothers = (BusLifeCycleEvent,)
    defaultValues = {
        "eventType": "busLifeCycleEvent",
        "event": "bus created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus created event",
        "classDescription": "class contained all basic information/functinality of a bus created event"
    }
