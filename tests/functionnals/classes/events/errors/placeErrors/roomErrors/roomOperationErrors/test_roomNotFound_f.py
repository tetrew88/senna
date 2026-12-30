"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.roomNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomNotFound
    target = RoomTarget()