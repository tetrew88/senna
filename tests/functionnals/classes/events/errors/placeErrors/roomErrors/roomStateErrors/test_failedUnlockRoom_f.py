"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedUnlockRoom import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockRoom_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockRoom

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockRoom
    target = RoomTarget()