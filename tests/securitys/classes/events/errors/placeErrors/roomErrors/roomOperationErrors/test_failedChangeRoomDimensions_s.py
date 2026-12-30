"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomDimensions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeRoomDimensions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeRoomDimensions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeRoomDimensions
    target = RoomTarget()