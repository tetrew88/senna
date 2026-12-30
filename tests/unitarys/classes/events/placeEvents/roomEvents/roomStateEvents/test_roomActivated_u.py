"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomActivated
    target = RoomTarget()
    mothers = (PlaceActivated, RoomStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "roomStateEvent",
        "event": "room activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room activated event",
        "classDescription": "class contained all basic information/functinality of a room activated event"
    }