"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_roomConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RoomConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RoomConformityChecked
    target = RoomTarget()