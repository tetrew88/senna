"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedCreateRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCreateRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCreateRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCreateRoom
    target = RoomTarget()
    mothers = (FailedCreatePlace, RoomLifeCycleError)
    defaultValues = {
        "eventType": "roomLifeCycleError",
        "event": "failed create room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed create room error",
        "classDescription": "class contained all basic information/functinality of a failed create room error"
    }