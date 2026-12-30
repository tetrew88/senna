"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomMetadataErrors.failedUpdateRoomIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateRoomIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateRoomIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateRoomIdentity
    target = RoomTarget()