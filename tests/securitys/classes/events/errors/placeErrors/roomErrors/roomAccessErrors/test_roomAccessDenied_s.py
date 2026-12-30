"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.roomAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomAccessDenied
    target = RoomTarget()