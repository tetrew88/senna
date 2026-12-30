"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedResetRoomTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetRoomTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetRoomTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetRoomTimeToLive
    target = RoomTarget()