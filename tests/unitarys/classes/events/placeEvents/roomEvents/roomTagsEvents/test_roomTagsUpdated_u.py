"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomTagsUpdated
    target = RoomTarget()
    mothers = (PlaceTagsUpdated, RoomTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "roomTagsEvent",
        "event": "room tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room tags updated event",
        "classDescription": "class contained all basic information/functinality of a room tags updated event"
    }