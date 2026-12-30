"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.roomLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_roomLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the RoomLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = RoomLifeCycleError
    target = RoomTarget()
    mothers = (PlaceLifeCycleError, RoomError)
    defaultValues = {
        "eventType": "roomLifeCycleError",
        "event": "room life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of room life cycle error",
        "classDescription": "class contained all basic information/functinality of all room life cycle error of the core"
    }