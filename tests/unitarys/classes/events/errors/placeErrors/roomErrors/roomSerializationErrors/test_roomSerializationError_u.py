"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomSerializationErrors.roomSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomSerializationError
    target = RoomTarget()
    mothers = (PlaceSerializationError, RoomError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "roomSerializationError",
        "event": "room serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of room serialization error",
        "classDescription": "class contained all basic information/functinality of all room serialization error of the core"
    }