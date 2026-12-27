"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.ramEvents.ramMetadataEvents.ramDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_ramDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RamDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RamDescriptionUpdated
    target = RamTarget()
    mothers = (SystemStockageDescriptionUpdated, RamMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "ramMetadataEvent",
        "event": "ram description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of ram description updated event",
        "classDescription": "class contained all basic information/functinality of a ram description updated event"
    }
