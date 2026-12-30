"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomTagsErrors.failedUpdateRoomTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRoomTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRoomTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRoomTags
    target = RoomTarget()