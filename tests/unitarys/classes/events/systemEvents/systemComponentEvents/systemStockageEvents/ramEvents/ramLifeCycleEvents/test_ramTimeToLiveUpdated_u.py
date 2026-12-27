"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamTimeToLiveUpdated
    target = RamTarget()
    mothers = (SystemStockageTimeToLiveUpdated, RamLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "ramLifeCycleEvent",
        "event": "ram time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram time to live updated event",
        "classDescription": "class contained all basic information/functinality of a ram time to live updated event"
    }
