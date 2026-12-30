"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRoomSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRoomSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRoomSourceName
    target = RoomTarget()