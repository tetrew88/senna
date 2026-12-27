"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamTagRemoved
    target = RamTarget()
    mothers = (SystemStockageTagRemoved, RamTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "ramTagsEvent",
        "event": "ram tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram tag removed event",
        "classDescription": "class contained all basic information/functinality of a ram tag removed event"
    }
