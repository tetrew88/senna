"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedChangeRoomState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeRoomState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeRoomState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeRoomState
    target = RoomTarget()