"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStorageEvents.roomSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomSaved
    target = RoomTarget()
    mothers = (PlaceSaved, RoomStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "roomStorageEvent",
        "event": "room saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room saved event",
        "classDescription": "class contained all basic information/functinality of a room saved event"
    }