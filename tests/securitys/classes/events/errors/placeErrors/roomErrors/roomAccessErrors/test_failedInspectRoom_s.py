"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.failedInspectRoom import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectRoom_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectRoom

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectRoom
    target = RoomTarget()