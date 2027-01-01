"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_busUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusUnregistered
    target = BusTarget()
    mothers = (BusStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "busStorageEvent",
        "event": "bus unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus unregistered event",
        "classDescription": "class contained all basic information/functinality of a bus unregistered event"
    }
