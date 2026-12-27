"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamExpired
    target = RamTarget()
    mothers = (SystemStockageExpired, RamLifeCycleEvent)
    defaultValues = {
        "eventType": "ramLifeCycleEvent",
        "event": "ram expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram expired event",
        "classDescription": "class contained all basic information/functinality of a ram expired event"
    }
