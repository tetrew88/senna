"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomLifeCycleErrors.failedUpdateRoomTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRoomTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRoomTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRoomTimeToLive
    target = RoomTarget()