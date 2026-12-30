"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.roomNotFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomNotFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomNotFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomNotFound
    target = RoomTarget()
    mothers = (PlaceNotFound, RoomOperationError)
    defaultValues = {
        "placeAction": "search",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationError",
        "event": "room not found",
        "eventCode": 404,
        "eventLevel": 2,
        "description": "instance of room not found error",
        "classDescription": "class contained all basic information/functinality of a room not found error"
    }