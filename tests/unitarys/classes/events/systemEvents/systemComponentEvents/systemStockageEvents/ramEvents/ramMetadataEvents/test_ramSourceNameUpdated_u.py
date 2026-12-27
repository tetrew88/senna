"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamSourceNameUpdated
    target = RamTarget()
    mothers = (SystemStockageSourceNameUpdated, RamMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "ramMetadataEvent",
        "event": "ram source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram source name updated event",
        "classDescription": "class contained all basic information/functinality of a ram source name updated event"
    }
