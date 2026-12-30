"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.roomExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomExpiredError
    target = RoomTarget()
    mothers = (PlaceExpiredError, RoomLifeCycleError)
    defaultValues = {
        "eventType": "roomLifeCycleError",
        "event": "room expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of room expired error",
        "classDescription": "class contained all basic information/functinality of a room expired error"
    }