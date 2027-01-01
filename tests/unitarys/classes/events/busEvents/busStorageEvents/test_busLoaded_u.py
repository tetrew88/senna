"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busStorageEvents.busLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_busLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the BusLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = BusLoaded
    target = BusTarget()
    mothers = (BusStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "busStorageEvent",
        "event": "bus loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of bus loaded event",
        "classDescription": "class contained all basic information/functinality of a bus loaded event"
    }
