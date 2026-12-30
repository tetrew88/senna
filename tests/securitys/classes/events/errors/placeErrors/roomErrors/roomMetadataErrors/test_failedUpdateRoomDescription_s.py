"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRoomDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRoomDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRoomDescription
    target = RoomTarget()