"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemStockageEvents.systemStockageSerializationEvents.systemStockageSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemStockageSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemStockageSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemStockageSerializationEvent
    target = SystemStockageTarget()
    mothers = (SystemComponentSerializationEvent, FolderSerializationEvent, SystemStockageEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "systemStockageSerializationEvent",
        "event": "system stockage serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system stockage serialization event",
        "classDescription": "class contained all basic information/functinality of a system stockage serialization event"
    }
