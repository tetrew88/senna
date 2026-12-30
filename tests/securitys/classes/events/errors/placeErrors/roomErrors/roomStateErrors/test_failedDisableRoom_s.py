"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.failedDisableRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableRoom
    target = RoomTarget()