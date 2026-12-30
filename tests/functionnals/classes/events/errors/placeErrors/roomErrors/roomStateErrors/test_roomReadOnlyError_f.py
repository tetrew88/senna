"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomReadOnlyError
    target = RoomTarget()