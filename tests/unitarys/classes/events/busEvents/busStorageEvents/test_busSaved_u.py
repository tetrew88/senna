"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_busSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusSaved
    target = BusTarget()
    mothers = (BusStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "busStorageEvent",
        "event": "bus saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus saved event",
        "classDescription": "class contained all basic information/functinality of a bus saved event"
    }
