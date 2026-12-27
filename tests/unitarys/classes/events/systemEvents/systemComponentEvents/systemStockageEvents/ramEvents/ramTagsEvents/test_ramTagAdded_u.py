"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamTagAdded
    target = RamTarget()
    mothers = (SystemStockageTagAdded, RamTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "ramTagsEvent",
        "event": "ram tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram tag added event",
        "classDescription": "class contained all basic information/functinality of a ram tag added event"
    }
