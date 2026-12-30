"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedChangeRoomState import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeRoomState_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeRoomState

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeRoomState
    target = RoomTarget()
    mothers = (FailedChangePlaceState, RoomStateError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "roomStateError",
        "event": "failed change room state",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change room state error",
        "classDescription": "class contained all basic information/functinality of a failed change room state error"
    }