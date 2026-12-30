"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomFloor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeRoomFloor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeRoomFloor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeRoomFloor
    target = RoomTarget()
    mothers = (RoomOperationError,)
    defaultValues = {
        "placeAction": "changeFloor",
        "placeAttributeName": "roomFloor",
        "placeOldValue": "",
        "placeNewValue": "",
        "eventType": "roomOperationError",
        "event": "failed change room floor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change room floor error",
        "classDescription": "class contained all basic information/functinality of a failed change room floor error"
    }