"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedDisableRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableRoom
    target = RoomTarget()
    mothers = (FailedDisablePlace, RoomStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "roomStateError",
        "event": "failed disable room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable room error",
        "classDescription": "class contained all basic information/functinality of a failed disable room error"
    }