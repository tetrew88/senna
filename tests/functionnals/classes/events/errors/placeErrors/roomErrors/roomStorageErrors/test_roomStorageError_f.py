"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStorageErrors.roomStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomStorageError
    target = RoomTarget()