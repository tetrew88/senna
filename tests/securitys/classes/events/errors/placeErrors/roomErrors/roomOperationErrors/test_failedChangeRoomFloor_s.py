"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomFloor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeRoomFloor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeRoomFloor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeRoomFloor
    target = RoomTarget()