"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomOperationErrors.roomOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomOperationError
    target = RoomTarget()