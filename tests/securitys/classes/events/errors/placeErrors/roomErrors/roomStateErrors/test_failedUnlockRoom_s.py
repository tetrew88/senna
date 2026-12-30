"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedUnlockRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockRoom
    target = RoomTarget()