"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomFloor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeRoomFloor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeRoomFloor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeRoomFloor
    target = RoomTarget()