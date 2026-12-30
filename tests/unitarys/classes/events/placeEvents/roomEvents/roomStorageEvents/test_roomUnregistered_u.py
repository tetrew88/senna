"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomUnregistered
    target = RoomTarget()
    mothers = (PlaceUnregistered, RoomStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "roomStorageEvent",
        "event": "room unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room unregistered event",
        "classDescription": "class contained all basic information/functinality of a room unregistered event"
    }