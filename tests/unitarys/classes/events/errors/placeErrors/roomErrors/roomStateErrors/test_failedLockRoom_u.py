"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedLockRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockRoom
    target = RoomTarget()
    mothers = (FailedLockPlace, RoomStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "roomStateError",
        "event": "failed lock room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock room error",
        "classDescription": "class contained all basic information/functinality of a failed lock room error"
    }