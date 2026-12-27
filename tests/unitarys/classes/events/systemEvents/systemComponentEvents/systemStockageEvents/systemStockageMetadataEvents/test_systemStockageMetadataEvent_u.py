"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageMetadataEvent
    target = SystemStockageTarget()
    mothers = (SystemComponentMetadataEvent, FolderMetadataEvent, SystemStockageEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "systemStockageMetadataEvent",
        "event": "system stockage metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage metadata event",
        "classDescription": "class contained all basic information/functinality of a system stockage metadata event"
    }
