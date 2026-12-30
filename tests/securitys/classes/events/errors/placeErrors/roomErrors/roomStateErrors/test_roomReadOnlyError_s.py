"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.roomErrors.roomStateErrors.roomReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomReadOnlyError
    target = RoomTarget()