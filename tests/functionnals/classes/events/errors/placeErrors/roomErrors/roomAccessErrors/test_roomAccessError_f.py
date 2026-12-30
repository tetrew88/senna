"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomAccessErrors.roomAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomAccessError
    target = RoomTarget()