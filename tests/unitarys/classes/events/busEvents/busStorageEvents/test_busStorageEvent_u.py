"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_busStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusStorageEvent
    target = BusTarget()
    mothers = (ClassStorageEvent, BusEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "busStorageEvent",
        "event": "bus storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus storage event",
        "classDescription": "class contained all basic information/functinality of a bus storage event"
    }
