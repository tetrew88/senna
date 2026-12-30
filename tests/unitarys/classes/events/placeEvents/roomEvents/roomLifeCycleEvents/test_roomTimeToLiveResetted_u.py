"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomLifeCycleEvents.roomTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomTimeToLiveResetted
    target = RoomTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (PlaceTimeToLiveResetted, RoomTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "roomLifeCycleEvent",
        "event": "room time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a room time to live resetted event"
    }