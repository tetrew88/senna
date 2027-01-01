"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_busRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusRegistered
    target = BusTarget()
    mothers = (BusStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "busStorageEvent",
        "event": "bus registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus registered event",
        "classDescription": "class contained all basic information/functinality of a bus registered event"
    }
