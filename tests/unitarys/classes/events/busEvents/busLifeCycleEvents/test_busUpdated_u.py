"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_busUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusUpdated
    target = BusTarget()
    mothers = (BusLifeCycleEvent,)
    defaultValues = {
        "eventType": "busLifeCycleEvent",
        "event": "bus updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus updated event",
        "classDescription": "class contained all basic information/functinality of a bus updated event"
    }
