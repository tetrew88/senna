"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomPriorityError
    target = RoomTarget()
    mothers = (PlacePriorityError, RoomStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "roomStateError",
        "event": "room priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of room priority error",
        "classDescription": "class contained all basic information/functinality of a room priority error"
    }