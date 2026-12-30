"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedLockRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockRoom
    target = RoomTarget()