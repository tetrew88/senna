"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageIdentityUpdated
    target = SystemStockageTarget()
    mothers = (SystemComponentIdentityUpdated, FolderIdentityUpdated, SystemStockageMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "systemStockageMetadataEvent",
        "event": "system stockage identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage identity updated event",
        "classDescription": "class contained all basic information/functinality of a system stockage identity updated event"
    }
