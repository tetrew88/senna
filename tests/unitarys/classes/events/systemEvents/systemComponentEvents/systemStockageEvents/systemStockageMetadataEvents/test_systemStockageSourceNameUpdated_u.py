"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageSourceNameUpdated
    target = SystemStockageTarget()
    mothers = (SystemComponentSourceNameUpdated, FolderSourceNameUpdated, SystemStockageMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "systemStockageMetadataEvent",
        "event": "system stockage source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage source name updated event",
        "classDescription": "class contained all basic information/functinality of a system stockage source name updated event"
    }
