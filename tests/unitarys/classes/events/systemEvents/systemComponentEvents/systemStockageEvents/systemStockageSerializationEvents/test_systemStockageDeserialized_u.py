"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageDeserialized
    target = SystemStockageTarget()
    mothers = (SystemComponentDeserialized, FolderDeserialized, SystemStockageSerializationEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemStockageSerializationEvent",
        "event": "system stockage deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage deserialized event",
        "classDescription": "class contained all basic information/functinality of a system stockage deserialized event"
    }
