"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomInitialized
    target = RoomTarget()
    mothers = (PlaceInitialized, RoomLifeCycleEvent)
    defaultValues = {
        "eventType": "roomLifeCycleEvent",
        "event": "room initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room initialized event",
        "classDescription": "class contained all basic information/functinality of a room initialized event"
    }