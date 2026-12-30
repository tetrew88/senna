"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedUpdateRoomTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRoomTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRoomTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRoomTimeToLive
    target = RoomTarget()