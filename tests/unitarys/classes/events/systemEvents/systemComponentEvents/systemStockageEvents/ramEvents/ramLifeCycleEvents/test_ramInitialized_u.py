"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamInitialized
    target = RamTarget()
    mothers = (SystemStockageInitialized, RamLifeCycleEvent)
    defaultValues = {
        "eventType": "ramLifeCycleEvent",
        "event": "ram initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram initialized event",
        "classDescription": "class contained all basic information/functinality of a ram initialized event"
    }
