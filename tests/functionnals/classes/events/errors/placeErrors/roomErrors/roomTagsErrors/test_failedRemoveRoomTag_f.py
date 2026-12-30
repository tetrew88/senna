"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.failedRemoveRoomTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveRoomTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveRoomTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveRoomTag
    target = RoomTarget()