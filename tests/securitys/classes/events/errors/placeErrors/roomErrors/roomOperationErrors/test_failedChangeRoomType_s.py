"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomType import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeRoomType_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeRoomType

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeRoomType
    target = RoomTarget()