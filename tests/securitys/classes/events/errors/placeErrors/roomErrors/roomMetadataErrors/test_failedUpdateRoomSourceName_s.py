"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRoomSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRoomSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRoomSourceName
    target = RoomTarget()