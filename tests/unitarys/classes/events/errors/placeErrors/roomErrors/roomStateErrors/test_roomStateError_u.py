"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomStateError
    target = RoomTarget()
    mothers = (PlaceStateError, RoomError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "roomStateError",
        "event": "room state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room state error",
        "classDescription": "class contained all basic information/functinality of all room state error of the core"
    }