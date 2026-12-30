"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomExpired
    target = RoomTarget()
    mothers = (PlaceExpired, RoomLifeCycleEvent)
    defaultValues = {
        "eventType": "roomLifeCycleEvent",
        "event": "room expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room expired event",
        "classDescription": "class contained all basic information/functinality of a room expired event"
    }