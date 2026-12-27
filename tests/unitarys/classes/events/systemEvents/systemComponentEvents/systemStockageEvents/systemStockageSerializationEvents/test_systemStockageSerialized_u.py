"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageSerialized
    target = SystemStockageTarget()
    mothers = (SystemComponentSerialized, FolderSerialized, SystemStockageSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemStockageSerializationEvent",
        "event": "system stockage serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage serialized event",
        "classDescription": "class contained all basic information/functinality of a system stockage serialized event"
    }
