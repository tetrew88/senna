"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRoomExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRoomExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRoomExtraData
    target = RoomTarget()