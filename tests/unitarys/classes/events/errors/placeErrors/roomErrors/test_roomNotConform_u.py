"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomNotConform
    target = RoomTarget()
    mothers = (PlaceNotConform, RoomError)
    defaultValues = {
        "eventType": "roomError",
        "event": "room not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of room not conform error",
        "classDescription": "class contained all basic information/functinality of a room not conform error"
    }