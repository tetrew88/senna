"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomUpdated
    target = RoomTarget()
    mothers = (PlaceUpdated, RoomLifeCycleEvent)
    defaultValues = {
        "eventType": "roomLifeCycleEvent",
        "event": "room updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room updated event",
        "classDescription": "class contained all basic information/functinality of a room updated event"
    }