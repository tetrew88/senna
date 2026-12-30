"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomAttributeNotConform
    target = RoomTarget()
    mothers = (PlaceAttributeNotConform, RoomError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "roomError",
        "event": "room attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of room attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a room attribute not conform error"
    }