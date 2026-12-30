"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRoomDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRoomDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRoomDescription
    target = RoomTarget()