"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.failedCheckRoomChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckRoomChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckRoomChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckRoomChecksum
    target = RoomTarget()