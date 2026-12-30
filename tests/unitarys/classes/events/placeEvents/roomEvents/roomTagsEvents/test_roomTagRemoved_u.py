"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomTagRemoved
    target = RoomTarget()
    mothers = (PlaceTagRemoved, RoomTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "roomTagsEvent",
        "event": "room tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room tag removed event",
        "classDescription": "class contained all basic information/functinality of a room tag removed event"
    }