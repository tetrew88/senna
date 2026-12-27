"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamLifeCycleEvent
    target = RamTarget()
    mothers = (SystemStockageLifeCycleEvent, RamEvent)
    defaultValues = {
        "eventType": "ramLifeCycleEvent",
        "event": "ram life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram life cycle event",
        "classDescription": "class contained all basic information/functinality of a ram life cycle event"
    }
