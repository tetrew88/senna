"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomActiveError
    target = RoomTarget()
    mothers = (PlaceActiveError, RoomStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "roomStateError",
        "event": "room active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of room active error",
        "classDescription": "class contained all basic information/functinality of a room active error"
    }