"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomDimensions import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeRoomDimensions_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeRoomDimensions

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeRoomDimensions
    target = RoomTarget()