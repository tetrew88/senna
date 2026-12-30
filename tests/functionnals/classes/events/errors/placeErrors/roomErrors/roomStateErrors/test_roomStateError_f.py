"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomStateError
    target = RoomTarget()