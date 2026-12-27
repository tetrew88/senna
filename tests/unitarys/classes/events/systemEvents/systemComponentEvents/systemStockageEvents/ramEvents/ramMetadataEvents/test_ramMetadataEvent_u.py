"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamMetadataEvent
    target = RamTarget()
    mothers = (SystemStockageMetadataEvent, RamEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "ramMetadataEvent",
        "event": "ram metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram metadata event",
        "classDescription": "class contained all basic information/functinality of a ram metadata event"
    }
