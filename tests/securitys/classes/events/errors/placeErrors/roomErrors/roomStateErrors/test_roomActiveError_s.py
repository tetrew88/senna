"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomActiveError
    target = RoomTarget()