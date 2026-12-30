"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceUnregistered
    target = PlaceTarget()
    mothers = (PlaceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "placeStorageEvent",
        "event": "place unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place unregistered event",
        "classDescription": "class contained all basic information/functinality of a place unregistered event"
    }