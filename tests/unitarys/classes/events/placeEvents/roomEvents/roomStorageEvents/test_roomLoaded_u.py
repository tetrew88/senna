"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomLoaded
    target = RoomTarget()
    mothers = (PlaceLoaded, RoomStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "roomStorageEvent",
        "event": "room loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room loaded event",
        "classDescription": "class contained all basic information/functinality of a room loaded event"
    }