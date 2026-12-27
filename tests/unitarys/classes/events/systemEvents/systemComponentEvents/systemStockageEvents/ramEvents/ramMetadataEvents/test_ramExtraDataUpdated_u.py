"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamExtraDataUpdated
    target = RamTarget()
    mothers = (SystemStockageExtraDataUpdated, RamMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "ramMetadataEvent",
        "event": "ram extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram extra data updated event",
        "classDescription": "class contained all basic information/functinality of a ram extra data updated event"
    }
