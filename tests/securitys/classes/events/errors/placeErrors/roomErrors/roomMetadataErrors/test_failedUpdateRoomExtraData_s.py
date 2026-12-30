"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRoomExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRoomExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRoomExtraData
    target = RoomTarget()