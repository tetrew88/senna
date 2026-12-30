"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedChangeRoomPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeRoomPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeRoomPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeRoomPriority
    target = RoomTarget()
    mothers = (FailedChangePlacePriority, RoomStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "roomStateError",
        "event": "failed change room priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change room priority error",
        "classDescription": "class contained all basic information/functinality of a failed change room priority error"
    }