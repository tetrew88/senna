"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomInactiveError
    target = RoomTarget()
    mothers = (PlaceInactiveError, RoomStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "roomStateError",
        "event": "room inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of room inactive error",
        "classDescription": "class contained all basic information/functinality of a room inactive error"
    }