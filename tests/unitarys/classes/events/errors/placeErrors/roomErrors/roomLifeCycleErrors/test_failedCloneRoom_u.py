"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedCloneRoom import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneRoom_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneRoom

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneRoom
    target = RoomTarget()
    mothers = (FailedClonePlace, RoomLifeCycleError)
    defaultValues = {
        "eventType": "roomLifeCycleError",
        "event": "failed clone room",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone room error",
        "classDescription": "class contained all basic information/functinality of a failed clone room error"
    }