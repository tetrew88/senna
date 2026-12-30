"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomLockedError
    target = RoomTarget()