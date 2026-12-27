"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageExtraDataUpdated
    target = SystemStockageTarget()
    mothers = (SystemComponentExtraDataUpdated, FolderExtraDataUpdated, SystemStockageMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "systemStockageMetadataEvent",
        "event": "system stockage extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage extra data updated event",
        "classDescription": "class contained all basic information/functinality of a system stockage extra data updated event"
    }
