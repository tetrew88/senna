"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.roomEvents.roomStateEvents.roomActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_roomActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the RoomActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = RoomActivated
    target = RoomTarget()