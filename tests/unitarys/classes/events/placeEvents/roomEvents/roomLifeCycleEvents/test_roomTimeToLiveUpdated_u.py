"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomTimeToLiveUpdated
    target = RoomTarget()
    mothers = (PlaceTimeToLiveUpdated, RoomLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "roomLifeCycleEvent",
        "event": "room time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room time to live updated event",
        "classDescription": "class contained all basic information/functinality of a room time to live updated event"
    }