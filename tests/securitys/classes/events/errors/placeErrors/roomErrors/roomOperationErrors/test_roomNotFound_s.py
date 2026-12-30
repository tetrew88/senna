"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.roomNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomNotFound
    target = RoomTarget()