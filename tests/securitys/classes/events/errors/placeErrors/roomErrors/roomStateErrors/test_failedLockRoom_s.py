"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedLockRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockRoom
    target = RoomTarget()