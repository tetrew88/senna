"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomActiveError
    target = RoomTarget()