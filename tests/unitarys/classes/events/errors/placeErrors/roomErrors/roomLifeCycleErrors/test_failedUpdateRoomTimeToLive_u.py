"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedUpdateRoomTimeToLive import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateRoomTimeToLive_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateRoomTimeToLive

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateRoomTimeToLive
    target = RoomTarget()
    mothers = (FailedUpdatePlaceTimeToLive, RoomLifeCycleError)
    defaultValues = {
        "eventType": "roomLifeCycleError",
        "event": "failed update room time to live",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update room time to live error",
        "classDescription": "class contained all basic information/functinality of a failed update room time to live error"
    }