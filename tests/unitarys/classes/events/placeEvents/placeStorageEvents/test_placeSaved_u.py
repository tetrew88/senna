"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceSaved
    target = PlaceTarget()
    mothers = (PlaceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "placeStorageEvent",
        "event": "place saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place saved event",
        "classDescription": "class contained all basic information/functinality of a place saved event"
    }