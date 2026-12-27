"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamIdentityUpdated
    target = RamTarget()
    mothers = (SystemStockageIdentityUpdated, RamMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "ramMetadataEvent",
        "event": "ram identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram identity updated event",
        "classDescription": "class contained all basic information/functinality of a ram identity updated event"
    }
