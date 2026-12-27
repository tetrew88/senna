"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramLifeCycleEvents.ramRefreshed import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramRefreshed_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamRefreshed

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamRefreshed
    target = RamTarget()
    mothers = (SystemStockageRefreshed, RamLifeCycleEvent)
    defaultValues = {
        "eventType": "ramLifeCycleEvent",
        "event": "ram refreshed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram refreshed event",
        "classDescription": "class contained all basic information/functinality of a ram refreshed event"
    }
