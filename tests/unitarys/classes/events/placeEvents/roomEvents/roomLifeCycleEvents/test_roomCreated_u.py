"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomCreated
    target = RoomTarget()
    mothers = (PlaceCreated, RoomLifeCycleEvent)
    defaultValues = {
        "eventType": "roomLifeCycleEvent",
        "event": "room created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room created event",
        "classDescription": "class contained all basic information/functinality of a room created event"
    }