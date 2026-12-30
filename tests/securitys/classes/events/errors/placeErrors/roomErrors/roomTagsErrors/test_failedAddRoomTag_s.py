"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.failedAddRoomTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddRoomTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddRoomTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddRoomTag
    target = RoomTarget()