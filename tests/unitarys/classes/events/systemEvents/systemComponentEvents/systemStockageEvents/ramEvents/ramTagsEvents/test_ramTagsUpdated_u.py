"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramTagsEvents.ramTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamTagsUpdated
    target = RamTarget()
    mothers = (SystemStockageTagsUpdated, RamTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "ramTagsEvent",
        "event": "ram tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram tags updated event",
        "classDescription": "class contained all basic information/functinality of a ram tags updated event"
    }
