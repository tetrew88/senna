"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedCheckRoomConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckRoomConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckRoomConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckRoomConformity
    target = RoomTarget()
    mothers = (FailedCheckPlaceConformity, RoomStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "roomStateError",
        "event": "failed check room conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check room conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check room conformity error"
    }