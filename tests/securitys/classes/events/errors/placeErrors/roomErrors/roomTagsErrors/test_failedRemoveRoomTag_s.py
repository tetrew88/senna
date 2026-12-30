"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.failedRemoveRoomTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveRoomTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveRoomTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveRoomTag
    target = RoomTarget()