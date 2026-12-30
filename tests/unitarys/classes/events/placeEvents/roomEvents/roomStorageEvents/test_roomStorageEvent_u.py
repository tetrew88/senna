"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomStorageEvent
    target = RoomTarget()
    mothers = (PlaceStorageEvent, RoomEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "roomStorageEvent",
        "event": "room storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room storage event",
        "classDescription": "class contained all basic information/functinality of a room storage event"
    }