"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.roomOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomOperationError
    target = RoomTarget()
    mothers = (PlaceOperationError, RoomOperationEvent, RoomError)
    defaultValues = {
        "placeAction": "",
        "placeAttributeName": "",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationError",
        "event": "room operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of room operation error",
        "classDescription": "class contained all basic information/functinality of all room operation error of the core"
    }