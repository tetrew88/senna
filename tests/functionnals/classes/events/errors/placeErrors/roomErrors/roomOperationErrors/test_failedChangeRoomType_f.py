"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.failedChangeRoomType import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeRoomType_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeRoomType

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeRoomType
    target = RoomTarget()