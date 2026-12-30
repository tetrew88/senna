"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomTagsEvents.roomTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomTagAdded
    target = RoomTarget()
    mothers = (PlaceTagAdded, RoomTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "roomTagsEvent",
        "event": "room tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room tag added event",
        "classDescription": "class contained all basic information/functinality of a room tag added event"
    }