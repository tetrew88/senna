"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceLoaded
    target = PlaceTarget()
    mothers = (PlaceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "placeStorageEvent",
        "event": "place loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place loaded event",
        "classDescription": "class contained all basic information/functinality of a place loaded event"
    }