"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomDisabled
    target = RoomTarget()
    mothers = (PlaceDisabled, RoomStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "roomStateEvent",
        "event": "room disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room disabled event",
        "classDescription": "class contained all basic information/functinality of a room disabled event"
    }