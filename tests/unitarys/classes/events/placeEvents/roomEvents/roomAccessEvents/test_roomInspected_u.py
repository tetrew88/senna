"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomAccessEvents.roomInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomInspected
    target = RoomTarget()
    mothers = (PlaceInspected, RoomAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "roomAccessEvent",
        "event": "room inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room inspected event",
        "classDescription": "class contained all basic information/functinality of a room inspected event"
    }