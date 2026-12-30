"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomUnlockedError
    target = RoomTarget()
    mothers = (PlaceUnlockedError, RoomStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "roomStateError",
        "event": "room unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of room unlocked error",
        "classDescription": "class contained all basic information/functinality of a room unlocked error"
    }