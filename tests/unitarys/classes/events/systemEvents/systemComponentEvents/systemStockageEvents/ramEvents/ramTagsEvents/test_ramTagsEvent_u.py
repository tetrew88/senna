"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamTagsEvent
    target = RamTarget()
    mothers = (SystemStockageTagsEvent, RamEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "ramTagsEvent",
        "event": "ram tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram tags event",
        "classDescription": "class contained all basic information/functinality of a ram tags event"
    }
