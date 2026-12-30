"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomRegistered
    target = RoomTarget()
    mothers = (PlaceRegistered, RoomStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "roomStorageEvent",
        "event": "room registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room registered event",
        "classDescription": "class contained all basic information/functinality of a room registered event"
    }