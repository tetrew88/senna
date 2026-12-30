"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomInactiveError
    target = RoomTarget()