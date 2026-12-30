"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.failedUpdateRoomTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRoomTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRoomTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRoomTags
    target = RoomTarget()