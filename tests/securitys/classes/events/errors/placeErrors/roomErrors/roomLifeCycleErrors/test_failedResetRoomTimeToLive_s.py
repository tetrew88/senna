"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedResetRoomTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetRoomTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetRoomTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetRoomTimeToLive
    target = RoomTarget()