"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomConformityChecked
    target = RoomTarget()