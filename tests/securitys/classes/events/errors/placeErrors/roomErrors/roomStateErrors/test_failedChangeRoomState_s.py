"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedChangeRoomState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeRoomState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeRoomState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeRoomState
    target = RoomTarget()