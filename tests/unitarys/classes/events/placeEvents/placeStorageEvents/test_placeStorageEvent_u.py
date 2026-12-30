"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceStorageEvent
    target = PlaceTarget()
    mothers = (ClassStorageEvent, PlaceEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "placeStorageEvent",
        "event": "place storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place storage event",
        "classDescription": "class contained all basic information/functinality of a place storage event"
    }