"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamEvent
    target = RamTarget()
    mothers = (SystemStockageEvent,)
    defaultValues = {
        "eventType": "ramEvent",
        "event": "ram event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram event",
        "classDescription": "class contained all basic information/functinality of all ram event of the core"
    }
