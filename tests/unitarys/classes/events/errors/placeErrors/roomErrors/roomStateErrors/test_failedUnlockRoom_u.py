"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedUnlockRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockRoom
    target = RoomTarget()
    mothers = (FailedUnlockPlace, RoomStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "roomStateError",
        "event": "failed unlock room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock room error",
        "classDescription": "class contained all basic information/functinality of a failed unlock room error"
    }