"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomError
    target = RoomTarget()
    mothers = (RoomEvent, PlaceError)
    defaultValues = {
        "eventType": "roomError",
        "event": "room error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room error",
        "classDescription": "class contained all basic information/functinality of all room error of the core"
    }