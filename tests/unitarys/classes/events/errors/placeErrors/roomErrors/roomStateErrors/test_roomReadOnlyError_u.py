"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomReadOnlyError
    target = RoomTarget()
    mothers = (PlaceReadOnlyError, RoomStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "roomStateError",
        "event": "room read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of room read only error",
        "classDescription": "class contained all basic information/functinality of a room read only error"
    }