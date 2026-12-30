"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedResetRoomTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedResetRoomTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedResetRoomTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedResetRoomTimeToLive
    target = RoomTarget()
    mothers = (FailedResetPlaceTimeToLive, RoomLifeCycleError)
    defaultValues = {
        "eventType": "roomLifeCycleError",
        "event": "failed reset room time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed reset room time to live error",
        "classDescription": "class contained all basic information/functinality of a failed reset room time to live error"
    }