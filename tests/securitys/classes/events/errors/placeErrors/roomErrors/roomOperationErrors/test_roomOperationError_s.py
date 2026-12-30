"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.roomOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomOperationError
    target = RoomTarget()