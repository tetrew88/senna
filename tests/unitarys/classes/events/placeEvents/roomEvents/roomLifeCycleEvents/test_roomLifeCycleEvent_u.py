"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomLifeCycleEvent
    target = RoomTarget()
    mothers = (PlaceLifeCycleEvent, RoomEvent)
    defaultValues = {
        "eventType": "roomLifeCycleEvent",
        "event": "room life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room life cycle event",
        "classDescription": "class contained all basic information/functinality of a room life cycle event"
    }