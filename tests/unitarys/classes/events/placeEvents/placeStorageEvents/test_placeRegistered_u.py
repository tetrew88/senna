"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceRegistered
    target = PlaceTarget()
    mothers = (PlaceStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "placeStorageEvent",
        "event": "place registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place registered event",
        "classDescription": "class contained all basic information/functinality of a place registered event"
    }