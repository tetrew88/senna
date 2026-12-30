"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedActivateRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateRoom
    target = RoomTarget()
    mothers = (FailedActivatePlace, RoomStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "roomStateError",
        "event": "failed activate room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate room error",
        "classDescription": "class contained all basic information/functinality of a failed activate room error"
    }