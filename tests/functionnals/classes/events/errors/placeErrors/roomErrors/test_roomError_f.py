"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomError
    target = RoomTarget()