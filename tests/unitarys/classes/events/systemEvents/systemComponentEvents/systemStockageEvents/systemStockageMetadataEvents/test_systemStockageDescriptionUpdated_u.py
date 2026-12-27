"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageMetadataEvents.systemStockageDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageDescriptionUpdated
    target = SystemStockageTarget()
    mothers = (SystemComponentDescriptionUpdated, FolderDescriptionUpdated, SystemStockageMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "systemStockageMetadataEvent",
        "event": "system stockage description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage description updated event",
        "classDescription": "class contained all basic information/functinality of a system stockage description updated event"
    }
