"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomConformityChecked
    target = RoomTarget()
    mothers = (PlaceConformityChecked, RoomStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "roomStateEvent",
        "event": "room conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room conformity checked event",
        "classDescription": "class contained all basic information/functinality of a room conformity checked event"
    }