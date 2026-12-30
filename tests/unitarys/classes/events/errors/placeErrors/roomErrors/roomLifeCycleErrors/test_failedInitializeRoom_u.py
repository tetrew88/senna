"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedInitializeRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeRoom
    target = RoomTarget()
    mothers = (FailedInitializePlace, RoomLifeCycleError)
    defaultValues = {
        "eventType": "roomLifeCycleError",
        "event": "failed initialize room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize room error",
        "classDescription": "class contained all basic information/functinality of a failed initialize room error"
    }