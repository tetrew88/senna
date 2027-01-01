"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busLifeCycleEvents.busTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_busTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusTimeToLiveUpdated
    target = BusTarget()
    mothers = (BusLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "busLifeCycleEvent",
        "event": "bus time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus time to live updated event",
        "classDescription": "class contained all basic information/functinality of a bus time to live updated event"
    }
