"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomPriorityError
    target = RoomTarget()