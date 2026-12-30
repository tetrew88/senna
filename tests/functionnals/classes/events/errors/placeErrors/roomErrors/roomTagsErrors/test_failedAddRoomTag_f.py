"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.failedAddRoomTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddRoomTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddRoomTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddRoomTag
    target = RoomTarget()