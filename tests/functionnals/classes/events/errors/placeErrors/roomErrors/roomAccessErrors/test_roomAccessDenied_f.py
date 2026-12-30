"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.roomAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomAccessDenied
    target = RoomTarget()