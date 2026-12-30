"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateRoomIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateRoomIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateRoomIdentity
    target = RoomTarget()