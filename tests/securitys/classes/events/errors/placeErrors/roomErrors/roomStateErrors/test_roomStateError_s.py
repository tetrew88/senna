"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomStateError
    target = RoomTarget()