"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomPriorityError
    target = RoomTarget()